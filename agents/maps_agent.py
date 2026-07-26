from services.maps_service import MapsService


class MapsAgent:

    def __init__(self):
        self.maps = MapsService()

    def search(self, job, country):

        return self.maps.search_places(
            job,
            country
        )
