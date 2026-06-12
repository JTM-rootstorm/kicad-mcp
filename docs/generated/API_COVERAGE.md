# KiPy API Coverage

| Status | Symbol | Kind | Tool | Reason |
|---|---|---|---|---|
| dataclass_or_type | `kipy.KiCad` | class |  | class/type is discoverable; constructors documented when inspectable |
| curated | `kipy.KiCad.check_version` | method_or_function | kicad.check_version |  |
| generated | `kipy.KiCad.from_client` | method_or_function | kicad.call_method |  |
| curated | `kipy.KiCad.get_api_version` | method_or_function | kicad.get_api_version |  |
| curated | `kipy.KiCad.get_board` | method_or_function | kicad.board_summary |  |
| curated | `kipy.KiCad.get_kicad_binary_path` | method_or_function | kicad.get_binary_path |  |
| curated | `kipy.KiCad.get_open_documents` | method_or_function | kicad.get_open_documents |  |
| blocked_mutation | `kipy.KiCad.get_plugin_settings_path` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.KiCad.get_project` | method_or_function | kicad.call_method |  |
| generated | `kipy.KiCad.get_text_as_shapes` | method_or_function | kicad.call_method |  |
| generated | `kipy.KiCad.get_text_extents` | method_or_function | kicad.call_method |  |
| generated | `kipy.KiCad.get_version` | method_or_function | kicad.call_method |  |
| generated | `kipy.KiCad.ping` | method_or_function | kicad.call_method |  |
| generated | `kipy.KiCad.run_action` | method_or_function | kicad.call_method |  |
| generated | `kipy.board` | module_ref |  |  |
| generated | `kipy.board_types` | module_ref |  |  |
| generated | `kipy.client` | module_ref |  |  |
| generated | `kipy.common_types` | module_ref |  |  |
| generated | `kipy.errors` | module_ref |  |  |
| generated | `kipy.geometry` | module_ref |  |  |
| generated | `kipy.kicad` | module_ref |  |  |
| generated | `kipy.kicad_api_version` | module_ref |  |  |
| generated | `kipy.project` | module_ref |  |  |
| generated | `kipy.project_types` | module_ref |  |  |
| generated | `kipy.proto` | module_ref |  |  |
| generated | `kipy.util` | module_ref |  |  |
| generated | `kipy.wrapper` | module_ref |  |  |
| dataclass_or_type | `kipy.kicad.ApiError` | class |  | class/type is discoverable; constructors documented when inspectable |
| blocked_mutation | `kipy.kicad.ApiError.add_note` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.kicad.ApiError.code` | property | kicad.call_method |  |
| generated | `kipy.kicad.ApiError.raw_message` | property | kicad.call_method |  |
| generated | `kipy.kicad.ApiError.with_traceback` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.kicad.Board` | class |  | class/type is discoverable; constructors documented when inspectable |
| blocked_mutation | `kipy.kicad.Board.add_to_selection` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.kicad.Board.begin_commit` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.check_padstack_presence_on_layers` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.clear_selection` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.client` | property | kicad.call_method |  |
| blocked_mutation | `kipy.kicad.Board.create_items` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.kicad.Board.document` | property | kicad.call_method |  |
| generated | `kipy.kicad.Board.drop_commit` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.expand_text_variables` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_active_layer` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_as_string` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_barcodes` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_connected_items` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_copper_layer_count` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_dimensions` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.kicad.Board.get_editor_appearance_settings` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.kicad.Board.get_enabled_layers` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_footprints` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_graphics_defaults` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_groups` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_item_bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_items` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_items_by_id` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_items_by_net` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_items_by_netclass` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_layer_name` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_netclass_for_nets` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_nets` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_origin` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_pad_shapes_as_polygons` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_pads` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_project` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_reference_images` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_selection` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_selection_as_string` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_shapes` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_stackup` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_text` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_title_block_info` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_tracks` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_vias` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_visible_layers` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.get_zones` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.hit_test` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.interactive_move` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Board.name` | property | kicad.call_method |  |
| generated | `kipy.kicad.Board.push_commit` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.kicad.Board.refill_zones` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.kicad.Board.remove_from_selection` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.kicad.Board.remove_items` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.kicad.Board.remove_items_by_id` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.kicad.Board.revert` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.kicad.Board.save` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.kicad.Board.save_as` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.kicad.Board.set_active_layer` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.kicad.Board.set_editor_appearance_settings` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.kicad.Board.set_enabled_layers` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.kicad.Board.set_origin` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.kicad.Board.set_title_block_info` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.kicad.Board.set_visible_layers` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.kicad.Board.update_items` | method_or_function |  | mutation-risk method requires explicit gates |
| dataclass_or_type | `kipy.kicad.Box2` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.kicad.Box2.center` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Box2.inflate` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Box2.merge` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Box2.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Box2.pos` | property | kicad.call_method |  |
| generated | `kipy.kicad.Box2.size` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.kicad.CompoundShape` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.kicad.CompoundShape.append` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.CompoundShape.proto` | property | kicad.call_method |  |
| generated | `kipy.kicad.CompoundShape.shapes` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.kicad.DocumentSpecifier` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.kicad.DocumentSpecifier.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.kicad.DocumentSpecifier.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.kicad.DocumentSpecifier.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentSpecifier.WhichOneof` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.DocumentType` | constant_or_value |  |  |
| dataclass_or_type | `kipy.kicad.Empty` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.kicad.Empty.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.kicad.Empty.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.kicad.Empty.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Empty.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.kicad.FutureVersionError` | class |  | class/type is discoverable; constructors documented when inspectable |
| blocked_mutation | `kipy.kicad.FutureVersionError.add_note` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.kicad.FutureVersionError.with_traceback` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.KICAD_API_VERSION` | constant_or_value |  |  |
| dataclass_or_type | `kipy.kicad.KiCad` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.kicad.KiCad.check_version` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.KiCad.from_client` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.KiCad.get_api_version` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.KiCad.get_board` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.KiCad.get_kicad_binary_path` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.KiCad.get_open_documents` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.kicad.KiCad.get_plugin_settings_path` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.kicad.KiCad.get_project` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.KiCad.get_text_as_shapes` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.KiCad.get_text_extents` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.KiCad.get_version` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.KiCad.ping` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.KiCad.run_action` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.kicad.KiCadClient` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.kicad.KiCadClient.connected` | property | kicad.call_method |  |
| generated | `kipy.kicad.KiCadClient.send` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.kicad.KiCadVersion` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.kicad.KiCadVersion.from_git_describe` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.KiCadVersion.from_proto` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Optional` | constant_or_value |  |  |
| dataclass_or_type | `kipy.kicad.Project` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.kicad.Project.document` | property | kicad.call_method |  |
| generated | `kipy.kicad.Project.expand_text_variables` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Project.get_net_classes` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Project.get_text_variables` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.Project.name` | property | kicad.call_method |  |
| generated | `kipy.kicad.Project.path` | property | kicad.call_method |  |
| blocked_mutation | `kipy.kicad.Project.set_text_variables` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.kicad.Sequence` | constant_or_value |  |  |
| dataclass_or_type | `kipy.kicad.Text` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.kicad.Text.attributes` | property | kicad.call_method |  |
| generated | `kipy.kicad.Text.position` | property | kicad.call_method |  |
| generated | `kipy.kicad.Text.proto` | property | kicad.call_method |  |
| generated | `kipy.kicad.Text.value` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.kicad.TextBox` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.kicad.TextBox.attributes` | property | kicad.call_method |  |
| generated | `kipy.kicad.TextBox.bottom_right` | property | kicad.call_method |  |
| generated | `kipy.kicad.TextBox.proto` | property | kicad.call_method |  |
| generated | `kipy.kicad.TextBox.size` | property | kicad.call_method |  |
| generated | `kipy.kicad.TextBox.top_left` | property | kicad.call_method |  |
| generated | `kipy.kicad.TextBox.value` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.kicad.Union` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.kicad.base_commands_pb2` | module_ref |  |  |
| generated | `kipy.kicad.base_types_pb2` | module_ref |  |  |
| generated | `kipy.kicad.commands` | module_ref |  |  |
| generated | `kipy.kicad.gettempdir` | method_or_function | kicad.call_method |  |
| generated | `kipy.kicad.os` | module_ref |  |  |
| generated | `kipy.kicad.platform` | module_ref |  |  |
| generated | `kipy.kicad.random` | module_ref |  |  |
| generated | `kipy.kicad.string` | module_ref |  |  |
| dataclass_or_type | `kipy.board.ApiError` | class |  | class/type is discoverable; constructors documented when inspectable |
| blocked_mutation | `kipy.board.ApiError.add_note` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.ApiError.code` | property | kicad.call_method |  |
| generated | `kipy.board.ApiError.raw_message` | property | kicad.call_method |  |
| generated | `kipy.board.ApiError.with_traceback` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.ApiStatusCode` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board.ArcTrack` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.ArcTrack.angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.center` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.end` | property | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.end_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.id` | property | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.layer` | property | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.length` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.locked` | property | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.mid` | property | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.net` | property | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.proto` | property | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.radius` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.start` | property | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.start_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.ArcTrack.width` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Barcode` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Barcode.error_correction` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.height` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.id` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.kind` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.knockout` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.knockout_margin` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.layer` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.locked` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.orientation` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.position` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.proto` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.show_text` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.text` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.text_height` | property | kicad.call_method |  |
| generated | `kipy.board.Barcode.width` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.BeginCommit` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.BeginCommit.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.BeginCommit.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.BeginCommit.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommit.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.BeginCommitResponse` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.BeginCommitResponse.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.BeginCommitResponse.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.BeginCommitResponse.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BeginCommitResponse.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Board` | class |  | class/type is discoverable; constructors documented when inspectable |
| blocked_mutation | `kipy.board.Board.add_to_selection` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.Board.begin_commit` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.check_padstack_presence_on_layers` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.clear_selection` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.client` | property | kicad.call_method |  |
| curated | `kipy.board.Board.create_items` | method_or_function | kicad.board_create_items |  |
| generated | `kipy.board.Board.document` | property | kicad.call_method |  |
| generated | `kipy.board.Board.drop_commit` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.expand_text_variables` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_active_layer` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_as_string` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_barcodes` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_connected_items` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_copper_layer_count` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_dimensions` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.Board.get_editor_appearance_settings` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.Board.get_enabled_layers` | method_or_function | kicad.call_method |  |
| curated | `kipy.board.Board.get_footprints` | method_or_function | kicad.board_list_footprints |  |
| generated | `kipy.board.Board.get_graphics_defaults` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_groups` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_item_bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_items` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_items_by_id` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_items_by_net` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_items_by_netclass` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_layer_name` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_netclass_for_nets` | method_or_function | kicad.call_method |  |
| curated | `kipy.board.Board.get_nets` | method_or_function | kicad.board_list_nets |  |
| generated | `kipy.board.Board.get_origin` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_pad_shapes_as_polygons` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_pads` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_project` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_reference_images` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_selection` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_selection_as_string` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_shapes` | method_or_function | kicad.call_method |  |
| curated | `kipy.board.Board.get_stackup` | method_or_function | kicad.board_get_stackup |  |
| generated | `kipy.board.Board.get_text` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.get_title_block_info` | method_or_function | kicad.call_method |  |
| curated | `kipy.board.Board.get_tracks` | method_or_function | kicad.board_list_tracks |  |
| curated | `kipy.board.Board.get_vias` | method_or_function | kicad.board_list_vias |  |
| generated | `kipy.board.Board.get_visible_layers` | method_or_function | kicad.call_method |  |
| curated | `kipy.board.Board.get_zones` | method_or_function | kicad.board_list_zones |  |
| generated | `kipy.board.Board.hit_test` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.interactive_move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Board.name` | property | kicad.call_method |  |
| generated | `kipy.board.Board.push_commit` | method_or_function | kicad.call_method |  |
| curated | `kipy.board.Board.refill_zones` | method_or_function | kicad.board_refill_zones |  |
| blocked_mutation | `kipy.board.Board.remove_from_selection` | method_or_function |  | mutation-risk method requires explicit gates |
| curated | `kipy.board.Board.remove_items` | method_or_function | kicad.board_remove_items |  |
| blocked_mutation | `kipy.board.Board.remove_items_by_id` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.board.Board.revert` | method_or_function |  | mutation-risk method requires explicit gates |
| curated | `kipy.board.Board.save` | method_or_function | kicad.board_save |  |
| blocked_mutation | `kipy.board.Board.save_as` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.board.Board.set_active_layer` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.board.Board.set_editor_appearance_settings` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.board.Board.set_enabled_layers` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.board.Board.set_origin` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.board.Board.set_title_block_info` | method_or_function |  | mutation-risk method requires explicit gates |
| blocked_mutation | `kipy.board.Board.set_visible_layers` | method_or_function |  | mutation-risk method requires explicit gates |
| curated | `kipy.board.Board.update_items` | method_or_function | kicad.board_update_items |  |
| dataclass_or_type | `kipy.board.BoardEditorAppearanceSettings` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.BoardEditorAppearanceSettings.board_flip` | property | kicad.call_method |  |
| generated | `kipy.board.BoardEditorAppearanceSettings.inactive_layer_display` | property | kicad.call_method |  |
| generated | `kipy.board.BoardEditorAppearanceSettings.net_color_display` | property | kicad.call_method |  |
| generated | `kipy.board.BoardEditorAppearanceSettings.proto` | property | kicad.call_method |  |
| generated | `kipy.board.BoardEditorAppearanceSettings.ratsnest_display` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.BoardItem` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.BoardItem.id` | property | kicad.call_method |  |
| generated | `kipy.board.BoardItem.proto` | property | kicad.call_method |  |
| generated | `kipy.board.BoardLayer` | constant_or_value |  |  |
| generated | `kipy.board.BoardLayerClass` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board.BoardLayerGraphicsDefaults` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.BoardLayerGraphicsDefaults.layer` | property | kicad.call_method |  |
| generated | `kipy.board.BoardLayerGraphicsDefaults.line_thickness` | property | kicad.call_method |  |
| generated | `kipy.board.BoardLayerGraphicsDefaults.proto` | property | kicad.call_method |  |
| generated | `kipy.board.BoardLayerGraphicsDefaults.text` | property | kicad.call_method |  |
| generated | `kipy.board.BoardOriginType` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board.BoardShape` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.BoardShape.attributes` | property | kicad.call_method |  |
| generated | `kipy.board.BoardShape.id` | property | kicad.call_method |  |
| generated | `kipy.board.BoardShape.layer` | property | kicad.call_method |  |
| generated | `kipy.board.BoardShape.locked` | property | kicad.call_method |  |
| generated | `kipy.board.BoardShape.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BoardShape.net` | property | kicad.call_method |  |
| generated | `kipy.board.BoardShape.proto` | property | kicad.call_method |  |
| generated | `kipy.board.BoardShape.rotate` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.BoardStackup` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.BoardStackup.layers` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackup.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.BoardStackupDielectricLayer` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.BoardStackupDielectricLayer.layers` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackupDielectricLayer.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.BoardStackupDielectricProperties` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.BoardStackupDielectricProperties.epsilon_r` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackupDielectricProperties.loss_tangent` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackupDielectricProperties.material_name` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackupDielectricProperties.proto` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackupDielectricProperties.thickness` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.BoardStackupLayer` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.BoardStackupLayer.color` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackupLayer.dielectric` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackupLayer.enabled` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackupLayer.layer` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackupLayer.material_name` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackupLayer.proto` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackupLayer.thickness` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackupLayer.type` | property | kicad.call_method |  |
| generated | `kipy.board.BoardStackupLayer.user_name` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.BoardText` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.BoardText.as_text` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BoardText.attributes` | property | kicad.call_method |  |
| generated | `kipy.board.BoardText.id` | property | kicad.call_method |  |
| generated | `kipy.board.BoardText.layer` | property | kicad.call_method |  |
| generated | `kipy.board.BoardText.locked` | property | kicad.call_method |  |
| generated | `kipy.board.BoardText.position` | property | kicad.call_method |  |
| generated | `kipy.board.BoardText.proto` | property | kicad.call_method |  |
| generated | `kipy.board.BoardText.value` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.BoardTextBox` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.BoardTextBox.as_textbox` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.BoardTextBox.attributes` | property | kicad.call_method |  |
| generated | `kipy.board.BoardTextBox.bottom_right` | property | kicad.call_method |  |
| generated | `kipy.board.BoardTextBox.id` | property | kicad.call_method |  |
| generated | `kipy.board.BoardTextBox.layer` | property | kicad.call_method |  |
| generated | `kipy.board.BoardTextBox.locked` | property | kicad.call_method |  |
| generated | `kipy.board.BoardTextBox.proto` | property | kicad.call_method |  |
| generated | `kipy.board.BoardTextBox.top_left` | property | kicad.call_method |  |
| generated | `kipy.board.BoardTextBox.value` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Box2` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Box2.center` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Box2.inflate` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Box2.merge` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Box2.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Box2.pos` | property | kicad.call_method |  |
| generated | `kipy.board.Box2.size` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Color` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Color.alpha` | property | kicad.call_method |  |
| generated | `kipy.board.Color.blue` | property | kicad.call_method |  |
| generated | `kipy.board.Color.green` | property | kicad.call_method |  |
| generated | `kipy.board.Color.proto` | property | kicad.call_method |  |
| generated | `kipy.board.Color.red` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Commit` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Commit.id` | property | kicad.call_method |  |
| generated | `kipy.board.CommitAction` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board.CreateItems` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.CreateItems.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.CreateItems.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.CreateItems.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItems.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.CreateItemsResponse` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.CreateItemsResponse.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.CreateItemsResponse.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.CreateItemsResponse.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.CreateItemsResponse.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.DeleteItems` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.DeleteItems.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.DeleteItems.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.DeleteItems.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItems.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.DeleteItemsResponse` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.DeleteItemsResponse.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.DeleteItemsResponse.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.DeleteItemsResponse.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DeleteItemsResponse.WhichOneof` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Dict` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board.Dimension` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Dimension.arrow_direction` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.arrow_length` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.extension_offset` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.id` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.keep_text_aligned` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.layer` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.line_thickness` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.locked` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.override_text` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.override_text_enabled` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.precision` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.prefix` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.proto` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.suffix` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.suppress_trailing_zeroes` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.text` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.text_position` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.unit` | property | kicad.call_method |  |
| generated | `kipy.board.Dimension.unit_format` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.DocumentSpecifier` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.DocumentSpecifier.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.DocumentSpecifier.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.DocumentSpecifier.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.DocumentSpecifier.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Empty` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Empty.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.Empty.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.Empty.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Empty.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.EndCommit` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.EndCommit.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.EndCommit.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.EndCommit.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommit.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.EndCommitResponse` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.EndCommitResponse.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.EndCommitResponse.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.EndCommitResponse.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.EndCommitResponse.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.FootprintInstance` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.FootprintInstance.attributes` | property | kicad.call_method |  |
| generated | `kipy.board.FootprintInstance.datasheet_field` | property | kicad.call_method |  |
| generated | `kipy.board.FootprintInstance.definition` | property | kicad.call_method |  |
| generated | `kipy.board.FootprintInstance.description_field` | property | kicad.call_method |  |
| generated | `kipy.board.FootprintInstance.id` | property | kicad.call_method |  |
| generated | `kipy.board.FootprintInstance.layer` | property | kicad.call_method |  |
| generated | `kipy.board.FootprintInstance.locked` | property | kicad.call_method |  |
| generated | `kipy.board.FootprintInstance.orientation` | property | kicad.call_method |  |
| generated | `kipy.board.FootprintInstance.position` | property | kicad.call_method |  |
| generated | `kipy.board.FootprintInstance.proto` | property | kicad.call_method |  |
| generated | `kipy.board.FootprintInstance.reference_field` | property | kicad.call_method |  |
| generated | `kipy.board.FootprintInstance.sheet_path` | property | kicad.call_method |  |
| generated | `kipy.board.FootprintInstance.texts_and_fields` | property | kicad.call_method |  |
| generated | `kipy.board.FootprintInstance.value_field` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.GetItems` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.GetItems.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.GetItems.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.GetItems.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItems.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.GetItemsById` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.GetItemsById.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.GetItemsById.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.GetItemsById.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsById.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.GetItemsResponse` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.GetItemsResponse.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.GetItemsResponse.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.GetItemsResponse.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.GetItemsResponse.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Group` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Group.id` | property | kicad.call_method |  |
| generated | `kipy.board.Group.items` | property | kicad.call_method |  |
| generated | `kipy.board.Group.name` | property | kicad.call_method |  |
| generated | `kipy.board.Group.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.HitTest` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.HitTest.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.HitTest.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.HitTest.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTest.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.HitTestResponse` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.HitTestResponse.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.HitTestResponse.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.HitTestResponse.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResponse.WhichOneof` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.HitTestResult` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board.Item` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Item.id` | property | kicad.call_method |  |
| generated | `kipy.board.Item.proto` | property | kicad.call_method |  |
| generated | `kipy.board.Iterable` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board.KIID` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.KIID.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.KIID.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.KIID.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KIID.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.KiCadClient` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.KiCadClient.connected` | property | kicad.call_method |  |
| generated | `kipy.board.KiCadClient.send` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.KiCadObjectType` | constant_or_value |  |  |
| generated | `kipy.board.List` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board.Net` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Net.code` | property | kicad.call_method |  |
| generated | `kipy.board.Net.name` | property | kicad.call_method |  |
| generated | `kipy.board.Net.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.NetClass` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.NetClass.board_color` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.bus_width` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.clearance` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.constituents` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.diff_pair_gap` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.diff_pair_track_width` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.diff_pair_via_gap` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.microvia_diameter` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.microvia_drill` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.name` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.priority` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.proto` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.schematic_color` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.track_width` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.type` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.via_diameter` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.via_drill` | property | kicad.call_method |  |
| generated | `kipy.board.NetClass.wire_width` | property | kicad.call_method |  |
| generated | `kipy.board.Optional` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board.Pad` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Pad.id` | property | kicad.call_method |  |
| generated | `kipy.board.Pad.net` | property | kicad.call_method |  |
| generated | `kipy.board.Pad.number` | property | kicad.call_method |  |
| generated | `kipy.board.Pad.pad_to_die_length` | property | kicad.call_method |  |
| generated | `kipy.board.Pad.pad_type` | property | kicad.call_method |  |
| generated | `kipy.board.Pad.padstack` | property | kicad.call_method |  |
| generated | `kipy.board.Pad.position` | property | kicad.call_method |  |
| generated | `kipy.board.Pad.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Ping` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Ping.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.Ping.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.Ping.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Ping.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.PolygonWithHoles` | class |  | class/type is discoverable; constructors documented when inspectable |
| blocked_mutation | `kipy.board.PolygonWithHoles.add_hole` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.PolygonWithHoles.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.PolygonWithHoles.holes` | property | kicad.call_method |  |
| generated | `kipy.board.PolygonWithHoles.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.PolygonWithHoles.outline` | property | kicad.call_method |  |
| generated | `kipy.board.PolygonWithHoles.proto` | property | kicad.call_method |  |
| blocked_mutation | `kipy.board.PolygonWithHoles.remove_hole` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.PolygonWithHoles.rotate` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Project` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Project.document` | property | kicad.call_method |  |
| generated | `kipy.board.Project.expand_text_variables` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Project.get_net_classes` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Project.get_text_variables` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Project.name` | property | kicad.call_method |  |
| generated | `kipy.board.Project.path` | property | kicad.call_method |  |
| blocked_mutation | `kipy.board.Project.set_text_variables` | method_or_function |  | mutation-risk method requires explicit gates |
| dataclass_or_type | `kipy.board.ReferenceImage` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.ReferenceImage.id` | property | kicad.call_method |  |
| generated | `kipy.board.ReferenceImage.image_data` | property | kicad.call_method |  |
| generated | `kipy.board.ReferenceImage.image_scale` | property | kicad.call_method |  |
| generated | `kipy.board.ReferenceImage.layer` | property | kicad.call_method |  |
| generated | `kipy.board.ReferenceImage.locked` | property | kicad.call_method |  |
| generated | `kipy.board.ReferenceImage.position` | property | kicad.call_method |  |
| generated | `kipy.board.ReferenceImage.proto` | property | kicad.call_method |  |
| generated | `kipy.board.ReferenceImage.transform_origin_offset` | property | kicad.call_method |  |
| generated | `kipy.board.Sequence` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board.TextAttributes` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.TextAttributes.angle` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.bold` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.font_name` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.horizontal_alignment` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.italic` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.keep_upright` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.line_spacing` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.mirrored` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.multiline` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.proto` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.size` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.stroke_width` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.underlined` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.vertical_alignment` | property | kicad.call_method |  |
| generated | `kipy.board.TextAttributes.visible` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.TitleBlockInfo` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.TitleBlockInfo.comments` | property | kicad.call_method |  |
| generated | `kipy.board.TitleBlockInfo.company` | property | kicad.call_method |  |
| generated | `kipy.board.TitleBlockInfo.date` | property | kicad.call_method |  |
| generated | `kipy.board.TitleBlockInfo.proto` | property | kicad.call_method |  |
| generated | `kipy.board.TitleBlockInfo.revision` | property | kicad.call_method |  |
| generated | `kipy.board.TitleBlockInfo.title` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Track` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Track.end` | property | kicad.call_method |  |
| generated | `kipy.board.Track.id` | property | kicad.call_method |  |
| generated | `kipy.board.Track.layer` | property | kicad.call_method |  |
| generated | `kipy.board.Track.length` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Track.locked` | property | kicad.call_method |  |
| generated | `kipy.board.Track.net` | property | kicad.call_method |  |
| generated | `kipy.board.Track.proto` | property | kicad.call_method |  |
| generated | `kipy.board.Track.start` | property | kicad.call_method |  |
| generated | `kipy.board.Track.width` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Union` | class |  | class/type is discoverable; constructors documented when inspectable |
| dataclass_or_type | `kipy.board.UpdateItems` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.UpdateItems.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.UpdateItems.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.UpdateItems.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItems.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.UpdateItemsResponse` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.UpdateItemsResponse.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board.UpdateItemsResponse.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board.UpdateItemsResponse.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.UpdateItemsResponse.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Vector2` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Vector2.angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Vector2.angle_degrees` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Vector2.length` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Vector2.proto` | property | kicad.call_method |  |
| generated | `kipy.board.Vector2.rotate` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Vector2.x` | property | kicad.call_method |  |
| generated | `kipy.board.Vector2.y` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Via` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Via.diameter` | property | kicad.call_method |  |
| generated | `kipy.board.Via.drill_diameter` | property | kicad.call_method |  |
| generated | `kipy.board.Via.id` | property | kicad.call_method |  |
| generated | `kipy.board.Via.locked` | property | kicad.call_method |  |
| generated | `kipy.board.Via.net` | property | kicad.call_method |  |
| generated | `kipy.board.Via.padstack` | property | kicad.call_method |  |
| generated | `kipy.board.Via.position` | property | kicad.call_method |  |
| generated | `kipy.board.Via.proto` | property | kicad.call_method |  |
| generated | `kipy.board.Via.type` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Wrapper` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Wrapper.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board.Zone` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board.Zone.border_hatch_pitch` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.border_style` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Zone.clearance` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.connection` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.fill_mode` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.filled` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.filled_polygons` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.id` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.is_rule_area` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Zone.island_mode` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.layers` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.locked` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.min_island_area` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.min_thickness` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Zone.name` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.net` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.outline` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.priority` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.proto` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.rotate` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.Zone.teardrop` | property | kicad.call_method |  |
| generated | `kipy.board.Zone.type` | property | kicad.call_method |  |
| generated | `kipy.board.base_types_pb2` | module_ref |  |  |
| generated | `kipy.board.board_commands_pb2` | module_ref |  |  |
| generated | `kipy.board.board_pb2` | module_ref |  |  |
| generated | `kipy.board.board_types_pb2` | module_ref |  |  |
| generated | `kipy.board.cast` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.editor_commands_pb2` | module_ref |  |  |
| generated | `kipy.board.overload` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.pack_any` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.project_commands_pb2` | module_ref |  |  |
| generated | `kipy.board.sleep` | constant_or_value |  |  |
| generated | `kipy.board.to_concrete_board_shape` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.to_concrete_dimension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board.unwrap` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.AlignedDimension` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.AlignedDimension.arrow_direction` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.arrow_length` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.end` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.extension_height` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.extension_offset` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.height` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.keep_text_aligned` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.line_thickness` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.override_text` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.override_text_enabled` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.precision` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.prefix` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.start` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.suffix` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.suppress_trailing_zeroes` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.text` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.text_position` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.unit` | property | kicad.call_method |  |
| generated | `kipy.board_types.AlignedDimension.unit_format` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Angle` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Angle.degrees` | property | kicad.call_method |  |
| generated | `kipy.board_types.Angle.normalize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Angle.normalize180` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Angle.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Angle.to_radians` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Any` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Any.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.Is` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.Pack` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board_types.Any.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board_types.Any.TypeName` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.Unpack` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Any.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Arc` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Arc.angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Arc.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.Arc.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Arc.center` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Arc.end` | property | kicad.call_method |  |
| generated | `kipy.board_types.Arc.end_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Arc.mid` | property | kicad.call_method |  |
| generated | `kipy.board_types.Arc.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Arc.radius` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Arc.start` | property | kicad.call_method |  |
| generated | `kipy.board_types.Arc.start_angle` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.ArcTrack` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.ArcTrack.angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.center` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.end` | property | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.end_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.length` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.mid` | property | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.net` | property | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.radius` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.start` | property | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.start_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ArcTrack.width` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Barcode` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Barcode.error_correction` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.height` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.kind` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.knockout` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.knockout_margin` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.orientation` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.position` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.show_text` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.text` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.text_height` | property | kicad.call_method |  |
| generated | `kipy.board_types.Barcode.width` | property | kicad.call_method |  |
| generated | `kipy.board_types.BarcodeErrorCorrection` | constant_or_value |  |  |
| generated | `kipy.board_types.BarcodeKind` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.Bezier` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Bezier.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.Bezier.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Bezier.control1` | property | kicad.call_method |  |
| generated | `kipy.board_types.Bezier.control2` | property | kicad.call_method |  |
| generated | `kipy.board_types.Bezier.end` | property | kicad.call_method |  |
| generated | `kipy.board_types.Bezier.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Bezier.start` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.BoardArc` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.BoardArc.angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.center` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.end` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.end_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.mid` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.net` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.radius` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.rotate` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.start` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardArc.start_angle` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.BoardBezier` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.BoardBezier.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardBezier.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardBezier.control1` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardBezier.control2` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardBezier.end` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardBezier.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardBezier.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardBezier.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardBezier.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardBezier.net` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardBezier.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardBezier.rotate` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardBezier.start` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.BoardCircle` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.BoardCircle.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardCircle.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardCircle.center` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardCircle.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardCircle.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardCircle.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardCircle.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardCircle.net` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardCircle.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardCircle.radius` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardCircle.radius_point` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardCircle.rotate` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.BoardEditorAppearanceSettings` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.BoardEditorAppearanceSettings.board_flip` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardEditorAppearanceSettings.inactive_layer_display` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardEditorAppearanceSettings.net_color_display` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardEditorAppearanceSettings.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardEditorAppearanceSettings.ratsnest_display` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardFlipMode` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.BoardItem` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.BoardItem.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardItem.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardLayer` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.BoardPolygon` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.BoardPolygon.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardPolygon.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardPolygon.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardPolygon.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardPolygon.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardPolygon.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardPolygon.net` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardPolygon.polygons` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardPolygon.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardPolygon.rotate` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.BoardRectangle` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.BoardRectangle.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardRectangle.bottom_right` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardRectangle.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardRectangle.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardRectangle.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardRectangle.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardRectangle.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardRectangle.net` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardRectangle.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardRectangle.rotate` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardRectangle.top_left` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.BoardSegment` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.BoardSegment.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardSegment.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardSegment.end` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardSegment.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardSegment.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardSegment.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardSegment.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardSegment.net` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardSegment.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardSegment.rotate` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardSegment.start` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.BoardShape` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.BoardShape.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardShape.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardShape.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardShape.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardShape.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardShape.net` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardShape.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardShape.rotate` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.BoardText` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.BoardText.as_text` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardText.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardText.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardText.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardText.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardText.position` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardText.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardText.value` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.BoardTextBox` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.BoardTextBox.as_textbox` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.BoardTextBox.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardTextBox.bottom_right` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardTextBox.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardTextBox.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardTextBox.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardTextBox.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardTextBox.top_left` | property | kicad.call_method |  |
| generated | `kipy.board_types.BoardTextBox.value` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Box2` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Box2.center` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Box2.inflate` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Box2.merge` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Box2.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Box2.pos` | property | kicad.call_method |  |
| generated | `kipy.board_types.Box2.size` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.CenterDimension` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.CenterDimension.arrow_direction` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.arrow_length` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.center` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.end` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.extension_offset` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.keep_text_aligned` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.line_thickness` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.override_text` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.override_text_enabled` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.precision` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.prefix` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.suffix` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.suppress_trailing_zeroes` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.text` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.text_position` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.unit` | property | kicad.call_method |  |
| generated | `kipy.board_types.CenterDimension.unit_format` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.ChamferedRectCorners` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.ChamferedRectCorners.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board_types.ChamferedRectCorners.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board_types.ChamferedRectCorners.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.ChamferedRectCorners.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Circle` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Circle.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.Circle.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Circle.center` | property | kicad.call_method |  |
| generated | `kipy.board_types.Circle.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Circle.radius` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Circle.radius_point` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dict` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.Dimension` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Dimension.arrow_direction` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.arrow_length` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.extension_offset` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.keep_text_aligned` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.line_thickness` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.override_text` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.override_text_enabled` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.precision` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.prefix` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.suffix` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.suppress_trailing_zeroes` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.text` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.text_position` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.unit` | property | kicad.call_method |  |
| generated | `kipy.board_types.Dimension.unit_format` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.DrillProperties` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.DrillProperties.diameter` | property | kicad.call_method |  |
| generated | `kipy.board_types.DrillProperties.end_layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.DrillProperties.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.DrillProperties.shape` | property | kicad.call_method |  |
| generated | `kipy.board_types.DrillProperties.start_layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.DrillShape` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.Field` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Field.field_id` | property | kicad.call_method |  |
| generated | `kipy.board_types.Field.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.Field.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.Field.name` | property | kicad.call_method |  |
| generated | `kipy.board_types.Field.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Field.text` | property | kicad.call_method |  |
| generated | `kipy.board_types.Field.visible` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Footprint` | class |  | class/type is discoverable; constructors documented when inspectable |
| blocked_mutation | `kipy.board_types.Footprint.add_item` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board_types.Footprint.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.Footprint.items` | property | kicad.call_method |  |
| generated | `kipy.board_types.Footprint.models` | property | kicad.call_method |  |
| generated | `kipy.board_types.Footprint.pads` | property | kicad.call_method |  |
| generated | `kipy.board_types.Footprint.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Footprint.shapes` | property | kicad.call_method |  |
| generated | `kipy.board_types.Footprint.texts` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Footprint3DModel` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Footprint3DModel.filename` | property | kicad.call_method |  |
| generated | `kipy.board_types.Footprint3DModel.offset` | property | kicad.call_method |  |
| generated | `kipy.board_types.Footprint3DModel.opacity` | property | kicad.call_method |  |
| generated | `kipy.board_types.Footprint3DModel.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Footprint3DModel.rotation` | property | kicad.call_method |  |
| generated | `kipy.board_types.Footprint3DModel.scale` | property | kicad.call_method |  |
| generated | `kipy.board_types.Footprint3DModel.visible` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.FootprintAttributes` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.FootprintAttributes.do_not_populate` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintAttributes.exclude_from_bill_of_materials` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintAttributes.exclude_from_position_files` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintAttributes.mounting_style` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintAttributes.not_in_schematic` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintAttributes.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.FootprintInstance` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.FootprintInstance.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintInstance.datasheet_field` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintInstance.definition` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintInstance.description_field` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintInstance.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintInstance.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintInstance.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintInstance.orientation` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintInstance.position` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintInstance.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintInstance.reference_field` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintInstance.sheet_path` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintInstance.texts_and_fields` | property | kicad.call_method |  |
| generated | `kipy.board_types.FootprintInstance.value_field` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.GraphicAttributes` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.GraphicAttributes.fill` | property | kicad.call_method |  |
| generated | `kipy.board_types.GraphicAttributes.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.GraphicAttributes.stroke` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Group` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Group.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.Group.items` | property | kicad.call_method |  |
| generated | `kipy.board_types.Group.name` | property | kicad.call_method |  |
| generated | `kipy.board_types.Group.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.InactiveLayerDisplayMode` | constant_or_value |  |  |
| generated | `kipy.board_types.IslandRemovalMode` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.Item` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Item.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.Item.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.KIID` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.KIID.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board_types.KIID.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board_types.KIID.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.KIID.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.LeaderDimension` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.LeaderDimension.arrow_direction` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.arrow_length` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.border_style` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.end` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.extension_offset` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.keep_text_aligned` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.line_thickness` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.override_text` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.override_text_enabled` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.precision` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.prefix` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.start` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.suffix` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.suppress_trailing_zeroes` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.text` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.text_position` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.unit` | property | kicad.call_method |  |
| generated | `kipy.board_types.LeaderDimension.unit_format` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.LibraryIdentifier` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.LibraryIdentifier.library` | property | kicad.call_method |  |
| generated | `kipy.board_types.LibraryIdentifier.name` | property | kicad.call_method |  |
| generated | `kipy.board_types.LibraryIdentifier.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.LockedState` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.Message` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Message.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.board_types.Message.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board_types.Message.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Message.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Net` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Net.code` | property | kicad.call_method |  |
| generated | `kipy.board_types.Net.name` | property | kicad.call_method |  |
| generated | `kipy.board_types.Net.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.NetColorDisplayMode` | constant_or_value |  |  |
| generated | `kipy.board_types.Optional` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.OrthogonalDimension` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.OrthogonalDimension.alignment` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.arrow_direction` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.arrow_length` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.end` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.extension_height` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.extension_offset` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.height` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.keep_text_aligned` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.line_thickness` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.override_text` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.override_text_enabled` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.precision` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.prefix` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.start` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.suffix` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.suppress_trailing_zeroes` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.text` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.text_position` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.unit` | property | kicad.call_method |  |
| generated | `kipy.board_types.OrthogonalDimension.unit_format` | property | kicad.call_method |  |
| generated | `kipy.board_types.PSS_CIRCLE` | constant_or_value |  |  |
| generated | `kipy.board_types.PST_NORMAL` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.Pad` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Pad.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.Pad.net` | property | kicad.call_method |  |
| generated | `kipy.board_types.Pad.number` | property | kicad.call_method |  |
| generated | `kipy.board_types.Pad.pad_to_die_length` | property | kicad.call_method |  |
| generated | `kipy.board_types.Pad.pad_type` | property | kicad.call_method |  |
| generated | `kipy.board_types.Pad.padstack` | property | kicad.call_method |  |
| generated | `kipy.board_types.Pad.position` | property | kicad.call_method |  |
| generated | `kipy.board_types.Pad.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.PadStack` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.PadStack.angle` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStack.back_outer_layers` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStack.copper_layer` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.PadStack.copper_layers` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStack.drill` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStack.front_outer_layers` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStack.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStack.is_masked` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.PadStack.layers` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStack.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStack.type` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStack.unconnected_layer_removal` | property | kicad.call_method |  |
| blocked_mutation | `kipy.board_types.PadStack.zone_settings` | property |  | mutation-risk method requires explicit gates |
| dataclass_or_type | `kipy.board_types.PadStackLayer` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.PadStackLayer.chamfer_ratio` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStackLayer.chamfered_corners` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStackLayer.corner_rounding_ratio` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStackLayer.custom_anchor_shape` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStackLayer.custom_shapes` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStackLayer.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStackLayer.offset` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStackLayer.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStackLayer.shape` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStackLayer.size` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStackLayer.trapezoid_delta` | property | kicad.call_method |  |
| blocked_mutation | `kipy.board_types.PadStackLayer.zone_settings` | property |  | mutation-risk method requires explicit gates |
| dataclass_or_type | `kipy.board_types.PadStackOuterLayer` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.PadStackOuterLayer.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.PadStackOuterLayer.solder_mask_mode` | property | kicad.call_method |  |
| blocked_mutation | `kipy.board_types.PadStackOuterLayer.solder_mask_settings` | property |  | mutation-risk method requires explicit gates |
| generated | `kipy.board_types.PadStackOuterLayer.solder_paste_mode` | property | kicad.call_method |  |
| blocked_mutation | `kipy.board_types.PadStackOuterLayer.solder_paste_settings` | property |  | mutation-risk method requires explicit gates |
| generated | `kipy.board_types.PadStackShape` | constant_or_value |  |  |
| generated | `kipy.board_types.PadStackType` | constant_or_value |  |  |
| generated | `kipy.board_types.PadType` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.PolyLineNode` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.PolyLineNode.arc` | property | kicad.call_method |  |
| generated | `kipy.board_types.PolyLineNode.from_point` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.PolyLineNode.from_xy` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.PolyLineNode.has_arc` | property | kicad.call_method |  |
| generated | `kipy.board_types.PolyLineNode.has_point` | property | kicad.call_method |  |
| generated | `kipy.board_types.PolyLineNode.point` | property | kicad.call_method |  |
| generated | `kipy.board_types.PolyLineNode.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Polygon` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Polygon.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.Polygon.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Polygon.polygons` | property | kicad.call_method |  |
| generated | `kipy.board_types.Polygon.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.PolygonWithHoles` | class |  | class/type is discoverable; constructors documented when inspectable |
| blocked_mutation | `kipy.board_types.PolygonWithHoles.add_hole` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board_types.PolygonWithHoles.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.PolygonWithHoles.holes` | property | kicad.call_method |  |
| generated | `kipy.board_types.PolygonWithHoles.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.PolygonWithHoles.outline` | property | kicad.call_method |  |
| generated | `kipy.board_types.PolygonWithHoles.proto` | property | kicad.call_method |  |
| blocked_mutation | `kipy.board_types.PolygonWithHoles.remove_hole` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.board_types.PolygonWithHoles.rotate` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.RadialDimension` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.RadialDimension.arrow_direction` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.arrow_length` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.center` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.extension_offset` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.keep_text_aligned` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.leader_length` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.line_thickness` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.override_text` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.override_text_enabled` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.precision` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.prefix` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.radius_point` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.suffix` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.suppress_trailing_zeroes` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.text` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.text_position` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.unit` | property | kicad.call_method |  |
| generated | `kipy.board_types.RadialDimension.unit_format` | property | kicad.call_method |  |
| generated | `kipy.board_types.RatsnestDisplayMode` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.Rectangle` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Rectangle.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.Rectangle.bottom_right` | property | kicad.call_method |  |
| generated | `kipy.board_types.Rectangle.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Rectangle.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Rectangle.top_left` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.ReferenceImage` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.ReferenceImage.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.ReferenceImage.image_data` | property | kicad.call_method |  |
| generated | `kipy.board_types.ReferenceImage.image_scale` | property | kicad.call_method |  |
| generated | `kipy.board_types.ReferenceImage.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.ReferenceImage.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.ReferenceImage.position` | property | kicad.call_method |  |
| generated | `kipy.board_types.ReferenceImage.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.ReferenceImage.transform_origin_offset` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Segment` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Segment.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.Segment.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Segment.end` | property | kicad.call_method |  |
| generated | `kipy.board_types.Segment.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Segment.start` | property | kicad.call_method |  |
| generated | `kipy.board_types.Self` | constant_or_value |  |  |
| generated | `kipy.board_types.Sequence` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.SheetPath` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.SheetPath.path` | property | kicad.call_method |  |
| generated | `kipy.board_types.SheetPath.path_human_readable` | property | kicad.call_method |  |
| generated | `kipy.board_types.SheetPath.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.SolderMaskMode` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.SolderMaskOverrides` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.SolderMaskOverrides.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.SolderMaskOverrides.solder_mask_margin` | property | kicad.call_method |  |
| generated | `kipy.board_types.SolderPasteMode` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.SolderPasteOverrides` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.SolderPasteOverrides.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.SolderPasteOverrides.solder_paste_margin` | property | kicad.call_method |  |
| generated | `kipy.board_types.SolderPasteOverrides.solder_paste_margin_ratio` | property | kicad.call_method |  |
| generated | `kipy.board_types.TeardropType` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.Text` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Text.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.Text.position` | property | kicad.call_method |  |
| generated | `kipy.board_types.Text.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Text.value` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.TextAttributes` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.TextAttributes.angle` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.bold` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.font_name` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.horizontal_alignment` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.italic` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.keep_upright` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.line_spacing` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.mirrored` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.multiline` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.size` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.stroke_width` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.underlined` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.vertical_alignment` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextAttributes.visible` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.TextBox` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.TextBox.attributes` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextBox.bottom_right` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextBox.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextBox.size` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextBox.top_left` | property | kicad.call_method |  |
| generated | `kipy.board_types.TextBox.value` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.ThermalSpokeSettings` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.ThermalSpokeSettings.angle` | property | kicad.call_method |  |
| generated | `kipy.board_types.ThermalSpokeSettings.gap` | property | kicad.call_method |  |
| generated | `kipy.board_types.ThermalSpokeSettings.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.ThermalSpokeSettings.width` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Track` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Track.end` | property | kicad.call_method |  |
| generated | `kipy.board_types.Track.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.Track.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.Track.length` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Track.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.Track.net` | property | kicad.call_method |  |
| generated | `kipy.board_types.Track.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Track.start` | property | kicad.call_method |  |
| generated | `kipy.board_types.Track.width` | property | kicad.call_method |  |
| generated | `kipy.board_types.UnconnectedLayerRemoval` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.Union` | class |  | class/type is discoverable; constructors documented when inspectable |
| dataclass_or_type | `kipy.board_types.Vector2` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Vector2.angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Vector2.angle_degrees` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Vector2.length` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Vector2.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Vector2.rotate` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Vector2.x` | property | kicad.call_method |  |
| generated | `kipy.board_types.Vector2.y` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Vector3D` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Vector3D.length` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Vector3D.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Vector3D.x` | property | kicad.call_method |  |
| generated | `kipy.board_types.Vector3D.y` | property | kicad.call_method |  |
| generated | `kipy.board_types.Vector3D.z` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Via` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Via.diameter` | property | kicad.call_method |  |
| generated | `kipy.board_types.Via.drill_diameter` | property | kicad.call_method |  |
| generated | `kipy.board_types.Via.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.Via.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.Via.net` | property | kicad.call_method |  |
| generated | `kipy.board_types.Via.padstack` | property | kicad.call_method |  |
| generated | `kipy.board_types.Via.position` | property | kicad.call_method |  |
| generated | `kipy.board_types.Via.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Via.type` | property | kicad.call_method |  |
| generated | `kipy.board_types.ViaType` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.Wrapper` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Wrapper.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.board_types.Zone` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.Zone.border_hatch_pitch` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.border_style` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Zone.clearance` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.connection` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.fill_mode` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.filled` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.filled_polygons` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.id` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.is_rule_area` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Zone.island_mode` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.layers` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.locked` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.min_island_area` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.min_thickness` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Zone.name` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.net` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.outline` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.priority` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.rotate` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.Zone.teardrop` | property | kicad.call_method |  |
| generated | `kipy.board_types.Zone.type` | property | kicad.call_method |  |
| generated | `kipy.board_types.ZoneBorderStyle` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.ZoneConnectionSettings` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.ZoneConnectionSettings.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.ZoneConnectionSettings.thermal_spokes` | property | kicad.call_method |  |
| generated | `kipy.board_types.ZoneConnectionSettings.zone_connection` | property | kicad.call_method |  |
| generated | `kipy.board_types.ZoneConnectionStyle` | constant_or_value |  |  |
| generated | `kipy.board_types.ZoneFillMode` | constant_or_value |  |  |
| dataclass_or_type | `kipy.board_types.ZoneFilledPolygons` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.ZoneFilledPolygons.layer` | property | kicad.call_method |  |
| generated | `kipy.board_types.ZoneFilledPolygons.proto` | property | kicad.call_method |  |
| generated | `kipy.board_types.ZoneFilledPolygons.shapes` | property | kicad.call_method |  |
| generated | `kipy.board_types.ZoneType` | constant_or_value |  |  |
| generated | `kipy.board_types.arc_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.arc_bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.arc_center` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.arc_end_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.arc_radius` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.arc_start_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.base_types_pb2` | module_ref |  |  |
| generated | `kipy.board_types.board_commands_pb2` | module_ref |  |  |
| generated | `kipy.board_types.board_types_pb2` | module_ref |  |  |
| dataclass_or_type | `kipy.board_types.deprecated` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.board_types.from_mm` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.is_copper_layer` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.iter_copper_layers` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.sys` | module_ref |  |  |
| generated | `kipy.board_types.to_concrete_board_shape` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.to_concrete_dimension` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.unpack_any` | method_or_function | kicad.call_method |  |
| generated | `kipy.board_types.unwrap` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.Arc` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.Arc.angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Arc.attributes` | property | kicad.call_method |  |
| generated | `kipy.common_types.Arc.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Arc.center` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Arc.end` | property | kicad.call_method |  |
| generated | `kipy.common_types.Arc.end_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Arc.mid` | property | kicad.call_method |  |
| generated | `kipy.common_types.Arc.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.Arc.radius` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Arc.start` | property | kicad.call_method |  |
| generated | `kipy.common_types.Arc.start_angle` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.Bezier` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.Bezier.attributes` | property | kicad.call_method |  |
| generated | `kipy.common_types.Bezier.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Bezier.control1` | property | kicad.call_method |  |
| generated | `kipy.common_types.Bezier.control2` | property | kicad.call_method |  |
| generated | `kipy.common_types.Bezier.end` | property | kicad.call_method |  |
| generated | `kipy.common_types.Bezier.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.Bezier.start` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.Box2` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.Box2.center` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Box2.inflate` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Box2.merge` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Box2.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Box2.pos` | property | kicad.call_method |  |
| generated | `kipy.common_types.Box2.size` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.Circle` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.Circle.attributes` | property | kicad.call_method |  |
| generated | `kipy.common_types.Circle.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Circle.center` | property | kicad.call_method |  |
| generated | `kipy.common_types.Circle.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.Circle.radius` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Circle.radius_point` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.Color` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.Color.alpha` | property | kicad.call_method |  |
| generated | `kipy.common_types.Color.blue` | property | kicad.call_method |  |
| generated | `kipy.common_types.Color.green` | property | kicad.call_method |  |
| generated | `kipy.common_types.Color.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.Color.red` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.Commit` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.Commit.id` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.CompoundShape` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.CompoundShape.append` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.CompoundShape.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.CompoundShape.shapes` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.GraphicAttributes` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.GraphicAttributes.fill` | property | kicad.call_method |  |
| generated | `kipy.common_types.GraphicAttributes.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.GraphicAttributes.stroke` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.GraphicFillAttributes` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.GraphicFillAttributes.color` | property | kicad.call_method |  |
| generated | `kipy.common_types.GraphicFillAttributes.filled` | property | kicad.call_method |  |
| generated | `kipy.common_types.GraphicFillAttributes.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.GraphicShape` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.GraphicShape.attributes` | property | kicad.call_method |  |
| generated | `kipy.common_types.GraphicShape.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.GraphicShape.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.HorizontalAlignment` | constant_or_value |  |  |
| dataclass_or_type | `kipy.common_types.KIID` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.KIID.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.common_types.KIID.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.common_types.KIID.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.KIID.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.LibraryIdentifier` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.LibraryIdentifier.library` | property | kicad.call_method |  |
| generated | `kipy.common_types.LibraryIdentifier.name` | property | kicad.call_method |  |
| generated | `kipy.common_types.LibraryIdentifier.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.Optional` | constant_or_value |  |  |
| dataclass_or_type | `kipy.common_types.Polygon` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.Polygon.attributes` | property | kicad.call_method |  |
| generated | `kipy.common_types.Polygon.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Polygon.polygons` | property | kicad.call_method |  |
| generated | `kipy.common_types.Polygon.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.PolygonWithHoles` | class |  | class/type is discoverable; constructors documented when inspectable |
| blocked_mutation | `kipy.common_types.PolygonWithHoles.add_hole` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.common_types.PolygonWithHoles.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.PolygonWithHoles.holes` | property | kicad.call_method |  |
| generated | `kipy.common_types.PolygonWithHoles.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.PolygonWithHoles.outline` | property | kicad.call_method |  |
| generated | `kipy.common_types.PolygonWithHoles.proto` | property | kicad.call_method |  |
| blocked_mutation | `kipy.common_types.PolygonWithHoles.remove_hole` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.common_types.PolygonWithHoles.rotate` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.Rectangle` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.Rectangle.attributes` | property | kicad.call_method |  |
| generated | `kipy.common_types.Rectangle.bottom_right` | property | kicad.call_method |  |
| generated | `kipy.common_types.Rectangle.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Rectangle.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.Rectangle.top_left` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.Segment` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.Segment.attributes` | property | kicad.call_method |  |
| generated | `kipy.common_types.Segment.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Segment.end` | property | kicad.call_method |  |
| generated | `kipy.common_types.Segment.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.Segment.start` | property | kicad.call_method |  |
| generated | `kipy.common_types.Sequence` | constant_or_value |  |  |
| dataclass_or_type | `kipy.common_types.SheetPath` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.SheetPath.path` | property | kicad.call_method |  |
| generated | `kipy.common_types.SheetPath.path_human_readable` | property | kicad.call_method |  |
| generated | `kipy.common_types.SheetPath.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.StrokeAttributes` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.StrokeAttributes.color` | property | kicad.call_method |  |
| generated | `kipy.common_types.StrokeAttributes.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.StrokeAttributes.style` | property | kicad.call_method |  |
| generated | `kipy.common_types.StrokeAttributes.width` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.Text` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.Text.attributes` | property | kicad.call_method |  |
| generated | `kipy.common_types.Text.position` | property | kicad.call_method |  |
| generated | `kipy.common_types.Text.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.Text.value` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.TextAttributes` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.TextAttributes.angle` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.bold` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.font_name` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.horizontal_alignment` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.italic` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.keep_upright` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.line_spacing` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.mirrored` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.multiline` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.size` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.stroke_width` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.underlined` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.vertical_alignment` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextAttributes.visible` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.TextBox` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.TextBox.attributes` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextBox.bottom_right` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextBox.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextBox.size` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextBox.top_left` | property | kicad.call_method |  |
| generated | `kipy.common_types.TextBox.value` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.TitleBlockInfo` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.TitleBlockInfo.comments` | property | kicad.call_method |  |
| generated | `kipy.common_types.TitleBlockInfo.company` | property | kicad.call_method |  |
| generated | `kipy.common_types.TitleBlockInfo.date` | property | kicad.call_method |  |
| generated | `kipy.common_types.TitleBlockInfo.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.TitleBlockInfo.revision` | property | kicad.call_method |  |
| generated | `kipy.common_types.TitleBlockInfo.title` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.common_types.Vector2` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.Vector2.angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Vector2.angle_degrees` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Vector2.length` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Vector2.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.Vector2.rotate` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.Vector2.x` | property | kicad.call_method |  |
| generated | `kipy.common_types.Vector2.y` | property | kicad.call_method |  |
| generated | `kipy.common_types.VerticalAlignment` | constant_or_value |  |  |
| dataclass_or_type | `kipy.common_types.Wrapper` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.Wrapper.proto` | property | kicad.call_method |  |
| generated | `kipy.common_types.arc_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.arc_bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.arc_center` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.arc_end_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.arc_radius` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.arc_start_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.base_types_pb2` | module_ref |  |  |
| dataclass_or_type | `kipy.common_types.deprecated` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.common_types.sys` | module_ref |  |  |
| generated | `kipy.common_types.to_concrete_shape` | method_or_function | kicad.call_method |  |
| generated | `kipy.common_types.types` | module_ref |  |  |
| dataclass_or_type | `kipy.geometry.Angle` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.geometry.Angle.degrees` | property | kicad.call_method |  |
| generated | `kipy.geometry.Angle.normalize` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.Angle.normalize180` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.Angle.proto` | property | kicad.call_method |  |
| generated | `kipy.geometry.Angle.to_radians` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.geometry.ArcStartMidEnd` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.geometry.ArcStartMidEnd.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.ArcStartMidEnd.center` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.ArcStartMidEnd.end` | property | kicad.call_method |  |
| generated | `kipy.geometry.ArcStartMidEnd.end_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.ArcStartMidEnd.mid` | property | kicad.call_method |  |
| generated | `kipy.geometry.ArcStartMidEnd.proto` | property | kicad.call_method |  |
| generated | `kipy.geometry.ArcStartMidEnd.radius` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.ArcStartMidEnd.start` | property | kicad.call_method |  |
| generated | `kipy.geometry.ArcStartMidEnd.start_angle` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.geometry.Box2` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.geometry.Box2.center` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.Box2.inflate` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.Box2.merge` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.Box2.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.Box2.pos` | property | kicad.call_method |  |
| generated | `kipy.geometry.Box2.size` | property | kicad.call_method |  |
| generated | `kipy.geometry.Optional` | constant_or_value |  |  |
| dataclass_or_type | `kipy.geometry.PolyLine` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.geometry.PolyLine.append` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.PolyLine.clear` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.geometry.PolyLine.closed` | property |  | mutation-risk method requires explicit gates |
| generated | `kipy.geometry.PolyLine.insert` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.PolyLine.nodes` | property | kicad.call_method |  |
| generated | `kipy.geometry.PolyLine.proto` | property | kicad.call_method |  |
| blocked_mutation | `kipy.geometry.PolyLine.remove` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.geometry.PolyLine.rotate` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.geometry.PolyLineNode` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.geometry.PolyLineNode.arc` | property | kicad.call_method |  |
| generated | `kipy.geometry.PolyLineNode.from_point` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.PolyLineNode.from_xy` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.PolyLineNode.has_arc` | property | kicad.call_method |  |
| generated | `kipy.geometry.PolyLineNode.has_point` | property | kicad.call_method |  |
| generated | `kipy.geometry.PolyLineNode.point` | property | kicad.call_method |  |
| generated | `kipy.geometry.PolyLineNode.proto` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.geometry.PolygonWithHoles` | class |  | class/type is discoverable; constructors documented when inspectable |
| blocked_mutation | `kipy.geometry.PolygonWithHoles.add_hole` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.geometry.PolygonWithHoles.bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.PolygonWithHoles.holes` | property | kicad.call_method |  |
| generated | `kipy.geometry.PolygonWithHoles.move` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.PolygonWithHoles.outline` | property | kicad.call_method |  |
| generated | `kipy.geometry.PolygonWithHoles.proto` | property | kicad.call_method |  |
| blocked_mutation | `kipy.geometry.PolygonWithHoles.remove_hole` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.geometry.PolygonWithHoles.rotate` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.Self` | constant_or_value |  |  |
| dataclass_or_type | `kipy.geometry.Union` | class |  | class/type is discoverable; constructors documented when inspectable |
| dataclass_or_type | `kipy.geometry.Vector2` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.geometry.Vector2.angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.Vector2.angle_degrees` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.Vector2.length` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.Vector2.proto` | property | kicad.call_method |  |
| generated | `kipy.geometry.Vector2.rotate` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.Vector2.x` | property | kicad.call_method |  |
| generated | `kipy.geometry.Vector2.y` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.geometry.Vector3D` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.geometry.Vector3D.length` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.Vector3D.proto` | property | kicad.call_method |  |
| generated | `kipy.geometry.Vector3D.x` | property | kicad.call_method |  |
| generated | `kipy.geometry.Vector3D.y` | property | kicad.call_method |  |
| generated | `kipy.geometry.Vector3D.z` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.geometry.Wrapper` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.geometry.Wrapper.proto` | property | kicad.call_method |  |
| generated | `kipy.geometry.annotations` | constant_or_value |  |  |
| generated | `kipy.geometry.arc_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.arc_bounding_box` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.arc_center` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.arc_end_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.arc_end_angle_degrees` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.arc_radius` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.arc_start_angle` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.arc_start_angle_degrees` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.from_mm` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.math` | module_ref |  |  |
| generated | `kipy.geometry.normalize_angle_degrees` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.normalize_angle_pi_radians` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.normalize_angle_radians` | method_or_function | kicad.call_method |  |
| generated | `kipy.geometry.sys` | module_ref |  |  |
| generated | `kipy.geometry.types` | module_ref |  |  |
| dataclass_or_type | `kipy.project.DocumentSpecifier` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.project.DocumentSpecifier.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.project.DocumentSpecifier.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.project.DocumentSpecifier.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentSpecifier.WhichOneof` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.DocumentType` | constant_or_value |  |  |
| dataclass_or_type | `kipy.project.Empty` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.project.Empty.ByteSize` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.Clear` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.ClearExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.ClearField` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.CopyFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.DiscardUnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.FindInitializationErrors` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.HasExtension` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.HasField` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.IsInitialized` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.ListFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.MergeFrom` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.MergeFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.ParseFromString` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.SerializePartialToString` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.SerializeToString` | method_or_function | kicad.call_method |  |
| blocked_mutation | `kipy.project.Empty.SetInParent` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.project.Empty.UnknownFields` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Empty.WhichOneof` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.project.KiCadClient` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.project.KiCadClient.connected` | property | kicad.call_method |  |
| generated | `kipy.project.KiCadClient.send` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.List` | constant_or_value |  |  |
| generated | `kipy.project.MapMergeMode` | constant_or_value |  |  |
| dataclass_or_type | `kipy.project.NetClass` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.project.NetClass.board_color` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.bus_width` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.clearance` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.constituents` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.diff_pair_gap` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.diff_pair_track_width` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.diff_pair_via_gap` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.microvia_diameter` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.microvia_drill` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.name` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.priority` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.proto` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.schematic_color` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.track_width` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.type` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.via_diameter` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.via_drill` | property | kicad.call_method |  |
| generated | `kipy.project.NetClass.wire_width` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.project.Project` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.project.Project.document` | property | kicad.call_method |  |
| generated | `kipy.project.Project.expand_text_variables` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Project.get_net_classes` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Project.get_text_variables` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.Project.name` | property | kicad.call_method |  |
| generated | `kipy.project.Project.path` | property | kicad.call_method |  |
| blocked_mutation | `kipy.project.Project.set_text_variables` | method_or_function |  | mutation-risk method requires explicit gates |
| dataclass_or_type | `kipy.project.TextVariables` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.project.TextVariables.items` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.TextVariables.keys` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.TextVariables.proto` | property | kicad.call_method |  |
| generated | `kipy.project.TextVariables.values` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.TextVariables.variables` | property | kicad.call_method |  |
| dataclass_or_type | `kipy.project.Union` | class |  | class/type is discoverable; constructors documented when inspectable |
| generated | `kipy.project.overload` | method_or_function | kicad.call_method |  |
| generated | `kipy.project.project_commands_pb2` | module_ref |  |  |
| generated | `kipy.project.project_settings_pb2` | module_ref |  |  |
| dataclass_or_type | `kipy.errors.ApiError` | class |  | class/type is discoverable; constructors documented when inspectable |
| blocked_mutation | `kipy.errors.ApiError.add_note` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.errors.ApiError.code` | property | kicad.call_method |  |
| generated | `kipy.errors.ApiError.raw_message` | property | kicad.call_method |  |
| generated | `kipy.errors.ApiError.with_traceback` | method_or_function | kicad.call_method |  |
| generated | `kipy.errors.ApiStatusCode` | constant_or_value |  |  |
| dataclass_or_type | `kipy.errors.ConnectionError` | class |  | class/type is discoverable; constructors documented when inspectable |
| blocked_mutation | `kipy.errors.ConnectionError.add_note` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.errors.ConnectionError.with_traceback` | method_or_function | kicad.call_method |  |
| dataclass_or_type | `kipy.errors.FutureVersionError` | class |  | class/type is discoverable; constructors documented when inspectable |
| blocked_mutation | `kipy.errors.FutureVersionError.add_note` | method_or_function |  | mutation-risk method requires explicit gates |
| generated | `kipy.errors.FutureVersionError.with_traceback` | method_or_function | kicad.call_method |  |
| generated | `kipy.util.board_layer` | module_ref |  |  |
| generated | `kipy.util.from_mm` | method_or_function | kicad.call_method |  |
| generated | `kipy.util.pack_any` | method_or_function | kicad.call_method |  |
| generated | `kipy.util.proto` | module_ref |  |  |
| generated | `kipy.util.to_mm` | method_or_function | kicad.call_method |  |
| generated | `kipy.util.units` | module_ref |  |  |
| generated | `kipy.util.unpack_any` | method_or_function | kicad.call_method |  |
| missing_optional | `kipy.utilities` | module |  | module import failed |
| missing_optional | `kipy.schematic` | module |  | module import failed |
| missing_optional | `kipy.schematic_types` | module |  | module import failed |
