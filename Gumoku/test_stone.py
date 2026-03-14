from stone import Stone


def test_stone_initialization():
    """Test that stones are created with correct player and size."""
    # Test Black Stone (True)
    black_stone = Stone(True)
    assert black_stone.player is True
    assert black_stone.STONE_RADIUS == 15

    # Test White Stone (False)
    white_stone = Stone(False)
    assert black_stone.player is True
    assert white_stone.player is False
