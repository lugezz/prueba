# Django Sport Events App

## Introduction

This application uses `Python 3`, `Django 4.1.x` and `Django REST framework 3.x`.

You're working on a site that aggregates sports results.

## Task Details

1. Please do NOT modify any tests unless specifically told to do so.
2. Make the tests pass by implementing the missing features in the production code.
3. There are multiple tests placed in the project that will help you verify your solution. Please use them as a guideline when developing the project. Keep in mind that only a subset of the tests is visible to you and that your solution will be tested against many edge cases.
4. Type annotations can help you occasionally.
 
### Part 1 - Token Auth - Nopass authentication

The implementation of this part allows for authentication with a temporary token sent via email.

1. `nopass/models.py` - the `generate_token` function should generate a random 6 characters long alphanumeric string.
2. `nopass/token_helper.py` - the `_create_temp_token` function should create and return a database entry with a token expiring after 15 minutes.
3. `nopass/token_helper.py` - the `_send_token` function should send the given token key in a plaintext and a html email. Please use `django.core.mail.send_mail(**kwargs)` to send the email.
4. `nopass/views.py` - the `POST` request - please call the `nopass.token_helper.create_and_send_token` function with the appropriate parameter.
5. `api/views.py` and `nopass/authentication.py` - implement the `TempTokenAuthentication` class and protect `APIStatsView` with it:
    * Clients should authenticate by passing the `TempToken` key in the `Authorization` header.
    * The authentication class should check `AuthToken` object properties like activation or expiration.
    * Display the HTTP 401 Status when something goes wrong.


### Part 2 - Sports Events - Bulk creation and grouping.

The temporary token allows you to add sports events with a result to the database.
In order to make Part1 and Part2 independent, the token check has been disabled here.

1. `sport/views.py` and `sport/serializers.py`:
    * the `GET` request (list and retrieve) on `SportEventViewSet` should return a serialized `SportEvent` with an extra key `results_categorized` (results grouped by a category). 
Example:
        ```json
        {
            "id": "20354d7a-e4fe-47af-8ff6-187bca92f3f9",
            "created_at": "2020-05-19T05:28:27.161878",
            "date": "2020-03-01T00:00:00",
            "distance_m": 5000,
            "email": "organizer@5k.run",
            "name": "5k RUN",
            "results_categorized": {
                "UNDEFINED": [
                    {
                        "id": "caa8b54a-eb5e-4134-8ae2-a3946a428ec7",
                        "event": "20354d7a-e4fe-47af-8ff6-187bca92f3f9",
                        "category": "UNDEFINED",
                        "name": "John Doe",
                        "time": "00:21:12"
                    }
                ],
                "MALE": [],
                "FEMALE": []
            }
        }
        ```
    * the `POST` request (create) should allow for creating many `SportsEvents` with many `Results` (bulk create). To see the whole example, check the `CREATE_BULK_DATA` in [`tests/__init__.py`](tests/__init__.py). Please return an empty JSON and the HTTP 201 status.


## Hints

You shouldn't modify the unit tests.

To execute the unit tests, use:

```
pip install -e . && pytest
```
