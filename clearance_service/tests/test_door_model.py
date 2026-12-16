from clearance_service.models.door import Door


def test_door_hash_eq():
    door1 = Door(3001, "door1")
    door2 = Door(3002, "door2")
    door_dupe = Door(3001, "dupe door")

    assert door1 == door_dupe
    assert door1 != door2
    try:
        door_set = {door1, door2, door_dupe}
    except Exception:
        assert False
    assert len(door_set) == 2


def test_get_names_using_cache_only_searches_uncached_doors(monkeypatch):
    """It should take cached names as-is and look up only the missing doors in CCure"""
    searched_door_ids = []

    def mock_get_names_by_ids(door_ids):
        searched_door_ids.extend(door_ids)
        return {door_id: f"ccuredoor{door_id}" for door_id in door_ids}

    monkeypatch.setattr(Door, "get_names_by_ids", mock_get_names_by_ids)

    door_names = Door.get_names_using_cache({3000, 3001}, {3000: "cacheddoor3000"})
    assert door_names == {3000: "cacheddoor3000", 3001: "ccuredoor3001"}
    assert searched_door_ids == [3001]
