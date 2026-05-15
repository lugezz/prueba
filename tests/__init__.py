import datetime
import typing

from sport.models import Result, SportEvent

CREATE_BULK_DATA: typing.Dict = {
    "runs": [
        {
            "date": "2020-03-01T00:00:00",
            "distance_m": 5000,
            "email": "organizer@5k.run",
            "name": "5k RUN",
            "results": [
                {"category": "MALE", "name": "John Doe 5", "time": "00:21:28"},
                {"category": "FEMALE", "name": "John Doe 4", "time": "00:20:21"},
                {"category": "FEMALE", "name": "John Doe 3", "time": "00:19:14"},
                {"category": "UNDEFINED", "name": "John Doe 2", "time": "00:18:07"},
                {"category": "MALE", "name": "John Doe 1", "time": "00:17:00"},
            ],
        },
        {
            "date": "2020-03-07T00:00:00",
            "distance_m": 10000,
            "email": "organizer@10k.run",
            "name": "10k RUN",
            "results": [
                {"category": "MALE", "name": "John Doe 5", "time": "00:55:28"},
                {"category": "FEMALE", "name": "John Doe 4", "time": "00:50:21"},
                {"category": "FEMALE", "name": "John Doe 3", "time": "00:45:14"},
                {"category": "UNDEFINED", "name": "John Doe 2", "time": "00:40:07"},
                {"category": "MALE", "name": "John Doe 1", "time": "00:35:00"},
            ],
        },
    ]
}


def event_factory() -> SportEvent:
    event = SportEvent.objects.create(
        name="5k RUN",
        distance_m=5000,
        date=datetime.datetime(2020, 3, 1),
        email="organizer@5k.run",
    )
    for i in range(0, 3):
        Result.objects.create(
            event=event,
            name=f"John Doe {i}",
            category=Result.MALE,
            time=datetime.time(0, 17 + i, 7 * i),
        )
    for i in range(0, 3):
        Result.objects.create(
            event=event,
            name=f"Jane Doe {i}",
            category=Result.FEMALE,
            time=datetime.time(0, 18 + i, 2 * i),
        )
    Result.objects.create(
        event=event,
        name="John Doe-Undef",
        category=Result.UNDEFINED,
        time=datetime.time(0, 21, 12),
    )

    return event
