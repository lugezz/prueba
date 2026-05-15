from django.urls import re_path
from rest_framework import routers
import api.views
import nopass.views
import sport.views

router = routers.SimpleRouter()
router.register("sport-events", sport.views.SportEventViewSet)

urlpatterns = router.urls + [
    re_path(r"^api/stats/$", api.views.APIStatsView.as_view(), name="stats"),
    re_path(
        r"^token/obtain/$", nopass.views.ObtainTempToken.as_view(), name="token-obtain"
    ),
]
