from typing import Optional

from clearance_service.models import acs, filters
from clearance_service.models.door import Door


class DoorGroup:
    def __init__(self, acs_id: int, name: str):
        self.id = acs_id
        self.name = name
        self.type = "door group"

    def populate_doors(self, cached_door_names: dict[int, Optional[str]]):
        """Set this group's member doors, taking door names from the cache where possible."""
        group_members = acs.group_member.search(
            [self.id],
            filters.GroupMemberFilter(lookups={"GroupID": filters.NFUZZ}),
            page_size=10000,
        )
        door_ids = {item["TargetObjectID"] for item in group_members}
        door_names = Door.get_names_using_cache(door_ids, cached_door_names)
        self.doors = [Door(door_id, door_names[door_id]) for door_id in sorted(door_names)]
