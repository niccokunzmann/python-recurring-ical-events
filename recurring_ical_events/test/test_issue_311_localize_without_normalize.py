"""A time zone with localize() but no normalize() is not a pytz time zone.

See https://github.com/PyCalendar/recurring-ical-events/issues/311
"""

import datetime


class FixedOffset(datetime.tzinfo):
    """Like dateparser's StaticTzInfo: it has localize() but no normalize()."""

    def utcoffset(self, dt):  # noqa: ARG002
        return datetime.timedelta(hours=1)

    def dst(self, dt):  # noqa: ARG002
        return datetime.timedelta(0)

    def tzname(self, dt):  # noqa: ARG002
        return "+01:00"

    def localize(self, dt, is_dst=False):  # noqa: ARG002, FBT002
        return dt.replace(tzinfo=self)


def test_query_between_dates_in_a_fixed_offset_time_zone(calendars):
    """event_10_times repeats daily at 07:45 Europe/Berlin, which is +01:00 in January."""
    time_zone = FixedOffset()

    events = calendars.event_10_times.between(
        datetime.datetime(2020, 1, 15, 7, tzinfo=time_zone),
        datetime.datetime(2020, 1, 15, 8, tzinfo=time_zone),
    )

    assert [event["DTSTART"].dt for event in events] == [
        datetime.datetime(2020, 1, 15, 7, 45, tzinfo=time_zone)
    ]
