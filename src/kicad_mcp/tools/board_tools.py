from __future__ import annotations

from pathlib import Path
from typing import Any

from kicad_mcp.safety.backups import create_backup
from kicad_mcp.safety.mutations import MutationPolicy
from kicad_mcp.safety.paths import resolve_inside_workspace
from kicad_mcp.serializers.kipy_json import to_jsonable
from kicad_mcp.session import KiCadSession
from kicad_mcp.types import err, ok


def _call_board_method(session: KiCadSession, names: list[str]) -> dict:
    board, board_err = session.get_board()
    if board_err:
        return board_err
    for name in names:
        func = getattr(board, name, None)
        if callable(func):
            return session.call_ipc(func)
    return err("KICAD_API_UNSUPPORTED", f"None of these board methods are exposed: {names}")


def _call_board_mutation(
    session: KiCadSession,
    names: list[str],
    *,
    args: list[Any] | None = None,
    dangerous: bool = False,
    confirm_mutation: bool = False,
    confirm_dangerous: bool = False,
) -> dict:
    gate = MutationPolicy(session.config.allow_mutations).require(
        confirm_mutation=confirm_mutation,
        dangerous=dangerous,
        confirm_dangerous=confirm_dangerous,
    )
    if gate:
        return gate
    board, board_err = session.get_board()
    if board_err:
        return board_err
    for name in names:
        func = getattr(board, name, None)
        if callable(func):
            return session.call_ipc(lambda: func(*(args or [])), mutation=True)
    return err("KICAD_API_UNSUPPORTED", f"None of these board methods are exposed: {names}")


def _try_count(obj: Any, names: list[str]) -> int | None:
    for name in names:
        func = getattr(obj, name, None)
        if callable(func):
            try:
                return len(func())
            except Exception:
                continue
    return None


def _read_board_list(board: Any, names: list[str]) -> tuple[list[Any] | None, dict | None]:
    for name in names:
        func = getattr(board, name, None)
        if callable(func):
            try:
                value = func()
            except Exception as exc:
                return None, err("KICAD_BOARD_QUERY_FAILED", "Board query failed.", method=name, exception=repr(exc))
            if value is None:
                return [], None
            try:
                return list(value), None
            except TypeError:
                return [value], None
    return None, err("KICAD_API_UNSUPPORTED", f"None of these board methods are exposed: {names}")


def _item_field(item: Any, names: list[str]) -> str | None:
    for name in names:
        value = getattr(item, name, None)
        try:
            if callable(value):
                value = value()
        except Exception:
            continue
        if value is not None:
            return str(value)
    return None


def _matches_filters(item: Any, *, net: str | None = None, layer: str | None = None) -> bool:
    if net is not None:
        item_net = _item_field(item, ["net", "net_name", "get_net", "get_net_name"])
        if item_net is not None and item_net != net:
            return False
    if layer is not None:
        item_layer = _item_field(item, ["layer", "layer_name", "get_layer", "get_layer_name"])
        if item_layer is not None and item_layer != layer:
            return False
    return True


def _paginate_items(
    session: KiCadSession,
    item_type: str,
    items: list[Any],
    *,
    limit: int = 100,
    cursor: str | None = None,
    include_pads: bool = False,
) -> dict:
    start = 0
    if cursor:
        try:
            start = max(0, int(cursor))
        except ValueError:
            return err("INVALID_CURSOR", "Cursor must be an integer offset.", cursor=cursor)
    limit = max(1, min(limit, 500))
    page = items[start : start + limit]
    serialized = []
    for item in page:
        handle = session.handles.put("item", item)
        item_data = to_jsonable(item)
        if isinstance(item_data, dict):
            item_data.setdefault("handle", handle)
            item_data.setdefault("item_type", item_type)
            if include_pads:
                pads = getattr(item, "get_pads", None) or getattr(item, "pads", None)
                if callable(pads):
                    try:
                        item_data["pads"] = to_jsonable(pads())
                    except Exception:
                        item_data["pads"] = {"_unserialized": "pad query failed"}
        else:
            item_data = {"handle": handle, "item_type": item_type, "value": item_data}
        serialized.append(item_data)
    next_offset = start + len(page)
    has_more = next_offset < len(items)
    return ok(
        {
            "items": serialized,
            "next_cursor": str(next_offset) if has_more else None,
            "count": len(serialized),
            "has_more": has_more,
        }
    )


def _list_board_items(
    session: KiCadSession,
    names: list[str],
    item_type: str,
    *,
    limit: int = 100,
    cursor: str | None = None,
    include_pads: bool = False,
    net: str | None = None,
    layer: str | None = None,
) -> dict:
    board, board_err = session.get_board()
    if board_err:
        return board_err
    items, list_err = _read_board_list(board, names)
    if list_err:
        return list_err
    filtered = [item for item in items or [] if _matches_filters(item, net=net, layer=layer)]
    return _paginate_items(
        session,
        item_type,
        filtered,
        limit=limit,
        cursor=cursor,
        include_pads=include_pads,
    )


def _board_path(board: Any) -> Path | None:
    for name in ["get_file_path", "get_filename", "get_path", "file_path", "filename", "path"]:
        value = getattr(board, name, None)
        try:
            if callable(value):
                value = value()
        except Exception:
            continue
        if value:
            return Path(str(value)).expanduser()
    return None


def register_board_tools(mcp, session: KiCadSession) -> None:
    @mcp.tool(name="kicad.board_summary")
    def board_summary() -> dict:
        board, board_err = session.get_board()
        if board_err:
            return board_err
        data = {
            "board_handle": "board:active",
            "type": type(board).__name__,
            "repr": repr(board)[:500],
            "footprint_count": _try_count(board, ["get_footprints", "footprints"]),
            "track_count": _try_count(board, ["get_tracks", "tracks"]),
            "via_count": _try_count(board, ["get_vias", "vias"]),
            "zone_count": _try_count(board, ["get_zones", "zones"]),
            "net_count": _try_count(board, ["get_nets", "nets"]),
        }
        return ok(data)

    @mcp.tool(name="kicad.board_get_as_string")
    def board_get_as_string(max_chars: int = 12000) -> dict:
        board, board_err = session.get_board()
        if board_err:
            return board_err
        text = str(board)
        return ok({"text": text[:max_chars], "truncated": len(text) > max_chars})

    @mcp.tool(name="kicad.board_list_items")
    def board_list_items(item_type: str | None = None, limit: int = 100, cursor: str | None = None) -> dict:
        if item_type in (None, "all"):
            board, board_err = session.get_board()
            if board_err:
                return board_err
            gathered: list[Any] = []
            for names in [
                ["get_items", "items"],
                ["get_footprints", "footprints"],
                ["get_tracks", "tracks"],
                ["get_vias", "vias"],
                ["get_zones", "zones"],
            ]:
                items, list_err = _read_board_list(board, names)
                if list_err is None and items:
                    gathered.extend(items)
            if gathered:
                return _paginate_items(session, "item", gathered, limit=limit, cursor=cursor)
            return _call_board_method(session, ["get_items", "items"])
        mapping = {
            "footprint": (["get_footprints", "footprints"], "footprint"),
            "track": (["get_tracks", "tracks"], "track"),
            "via": (["get_vias", "vias"], "via"),
            "zone": (["get_zones", "zones"], "zone"),
            "net": (["get_nets", "nets"], "net"),
        }
        if item_type not in mapping:
            return err("INVALID_ITEM_TYPE", "Unsupported item_type filter.", item_type=item_type)
        names, label = mapping[item_type]
        return _list_board_items(session, names, label, limit=limit, cursor=cursor)

    @mcp.tool(name="kicad.board_list_footprints")
    def board_list_footprints(limit: int = 100, cursor: str | None = None, include_pads: bool = False) -> dict:
        return _list_board_items(
            session,
            ["get_footprints", "footprints"],
            "footprint",
            limit=limit,
            cursor=cursor,
            include_pads=include_pads,
        )

    @mcp.tool(name="kicad.board_list_tracks")
    def board_list_tracks(limit: int = 100, cursor: str | None = None, net: str | None = None, layer: str | None = None) -> dict:
        return _list_board_items(
            session,
            ["get_tracks", "tracks"],
            "track",
            limit=limit,
            cursor=cursor,
            net=net,
            layer=layer,
        )

    @mcp.tool(name="kicad.board_list_vias")
    def board_list_vias(limit: int = 100, cursor: str | None = None, net: str | None = None) -> dict:
        return _list_board_items(session, ["get_vias", "vias"], "via", limit=limit, cursor=cursor, net=net)

    @mcp.tool(name="kicad.board_list_zones")
    def board_list_zones(limit: int = 100, cursor: str | None = None, net: str | None = None, layer: str | None = None) -> dict:
        return _list_board_items(
            session,
            ["get_zones", "zones"],
            "zone",
            limit=limit,
            cursor=cursor,
            net=net,
            layer=layer,
        )

    @mcp.tool(name="kicad.board_list_nets")
    def board_list_nets() -> dict:
        return _list_board_items(session, ["get_nets", "nets"], "net")

    @mcp.tool(name="kicad.board_get_stackup")
    def board_get_stackup() -> dict:
        return _call_board_method(session, ["get_stackup", "stackup"])

    @mcp.tool(name="kicad.board_get_design_rules")
    def board_get_design_rules() -> dict:
        return _call_board_method(session, ["get_design_rules", "design_rules"])

    @mcp.tool(name="kicad.board_get_custom_design_rules")
    def board_get_custom_design_rules() -> dict:
        return _call_board_method(session, ["get_custom_design_rules", "custom_design_rules"])

    @mcp.tool(name="kicad.board_create_items")
    def board_create_items(items: list[dict], confirm_mutation: bool = False) -> dict:
        return _call_board_mutation(
            session,
            ["create_items", "add_items"],
            args=[items],
            confirm_mutation=confirm_mutation,
        )

    @mcp.tool(name="kicad.board_update_items")
    def board_update_items(items: list[dict], confirm_mutation: bool = False) -> dict:
        return _call_board_mutation(
            session,
            ["update_items", "set_items"],
            args=[items],
            confirm_mutation=confirm_mutation,
        )

    @mcp.tool(name="kicad.board_remove_items")
    def board_remove_items(
        item_handles: list[str],
        confirm_mutation: bool = False,
        confirm_dangerous: bool = False,
    ) -> dict:
        gate = MutationPolicy(session.config.allow_mutations).require(
            confirm_mutation=confirm_mutation,
            dangerous=True,
            confirm_dangerous=confirm_dangerous,
        )
        if gate:
            return gate
        removed_items = []
        for handle in item_handles:
            try:
                removed_items.append(session.handles.get(handle))
            except KeyError:
                return err("HANDLE_NOT_FOUND", "No object exists for that handle.", handle=handle)
        return _call_board_mutation(
            session,
            ["remove_items", "delete_items"],
            args=[removed_items],
            dangerous=True,
            confirm_mutation=True,
            confirm_dangerous=True,
        )

    @mcp.tool(name="kicad.board_refill_zones")
    def board_refill_zones(confirm_mutation: bool = False) -> dict:
        return _call_board_mutation(
            session,
            ["refill_zones", "fill_zones"],
            confirm_mutation=confirm_mutation,
        )

    @mcp.tool(name="kicad.board_save")
    def board_save(confirm_mutation: bool = False, confirm_dangerous: bool = False) -> dict:
        gate = MutationPolicy(session.config.allow_mutations).require(
            confirm_mutation=confirm_mutation,
            dangerous=True,
            confirm_dangerous=confirm_dangerous,
        )
        if gate:
            return gate
        board, board_err = session.get_board()
        if board_err:
            return board_err
        warnings = []
        backup_path = None
        path = _board_path(board)
        if path is not None and session.config.workspace_root is not None:
            try:
                resolved = resolve_inside_workspace(session.config.workspace_root, path)
            except PermissionError:
                return err("WORKSPACE_PATH_DENIED", "Board path is outside workspace root.", path=str(path))
            if resolved.exists():
                backup_path = create_backup(session.config.workspace_root, resolved)
            else:
                warnings.append("board path was resolved but does not exist; no backup created")
        else:
            warnings.append("board path could not be determined; save relies on dangerous confirmation")
        for name in ["save", "Save"]:
            func = getattr(board, name, None)
            if callable(func):
                result = session.call_ipc(func, mutation=True)
                if result.get("ok"):
                    result["data"] = {
                        "saved": True,
                        "backup_path": str(backup_path) if backup_path else None,
                        "warnings": warnings,
                        "result": result.get("data"),
                    }
                return result
        return err("KICAD_API_UNSUPPORTED", "Installed kipy board object does not expose save().")
