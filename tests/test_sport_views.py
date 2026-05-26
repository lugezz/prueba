import copy
import datetime

from unittest import mock
from unittest.mock import patch

from rest_framework import status
from rest_framework.reverse import reverse
from rest_framework.test import APITransactionTestCase

from sport.views import SportEventViewSet
from tests import CREATE_BULK_DATA, event_factory


@patch.object(SportEventViewSet, "authentication_classes", new=[])
class TestSportEventCreateBulkViewSet(APITransactionTestCase):
    def test_success_http_response_status(self):
        response = self.client.post(self._url, data=CREATE_BULK_DATA, format="json")
        assert response.status_code == status.HTTP_201_CREATED, response.content

    def test_success_should_create_objects(self):
        from sport.models import SportEvent, Result

        self.client.post(self._url, data=CREATE_BULK_DATA, format="json")

        assert SportEvent.objects.count() == 2 == len(CREATE_BULK_DATA["runs"])
        assert Result.objects.count() == 10

    def test_fail_empty_results(self):
        incorrect_data = copy.deepcopy(CREATE_BULK_DATA)
        incorrect_data["runs"][0]["results"] = None
        incorrect_data["runs"][1]["results"] = None

        response = self.client.post(self._url, data=incorrect_data, format="json")
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.json() == [
            {"results": ["This field may not be null."]},
            {"results": ["This field may not be null."]},
        ]

    def test_list_results_categorized_key(self):
        event_factory()
        response = self.client.get(self._url, format="json")

        assert "results_categorized" in response.json()[0]

    def test_retrieve_results_categorized_key(self):
        event = event_factory()
        response = self.client.get(f"{self._url}{event.id}/", format="json")

        assert "results_categorized" in response.json()

    def test_retrieve_results_categorized_inner_keys(self):
        from sport.models import Result

        event = event_factory()
        response = self.client.get(f"{self._url}{event.id}/", format="json")

        assert set(response.json()["results_categorized"].keys()) == set(
            dict(Result.CATEGORIES)
        )

    def test_retrieve_no_results(self):
        from sport.models import SportEvent

        event = SportEvent.objects.create(
            name="5k RUN",
            distance_m=5000,
            date=datetime.datetime(2020, 3, 1),
            email="organizer@5k.run",
        )

        response = self.client.get(f"{self._url}{event.id}/", format="json")
        assert 'results' not in response.json()
        assert response.json() == {
            "id": str(event.id),
            "created_at": mock.ANY,
            "date": mock.ANY,
            "distance_m": 5000,
            "email": event.email,
            "name": event.name,
            "results_categorized": {"UNDEFINED": [], "MALE": [], "FEMALE": []},
        }

    def setUp(self):
        self._url = reverse("sportevent-list")
