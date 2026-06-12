from kicad_mcp.safety.mutations import MutationPolicy, classify_method_mutation_risk


def test_mutation_disabled_blocks():
    result = MutationPolicy(False).require(confirm_mutation=True)
    assert result is not None
    assert result["error_code"] == "MUTATION_DISABLED"


def test_mutation_requires_confirmation():
    result = MutationPolicy(True).require(confirm_mutation=False)
    assert result is not None
    assert result["error_code"] == "MUTATION_CONFIRMATION_REQUIRED"


def test_dangerous_requires_confirmation():
    result = MutationPolicy(True).require(confirm_mutation=True, dangerous=True, confirm_dangerous=False)
    assert result is not None
    assert result["error_code"] == "DANGEROUS_CONFIRMATION_REQUIRED"


def test_method_risk_names():
    assert classify_method_mutation_risk("save") == "mutation_risk"
    assert classify_method_mutation_risk("get_tracks") == "read_only_or_unknown"
