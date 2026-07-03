from datetime import datetime, timedelta


def get_day_range_timestamps(target_date: datetime | None = None) -> tuple[int, int]:
    """
    Retorna o timestamp Unix correspondente ao início e ao fim do dia.
    """

    if target_date is None:
        target_date = datetime.now()

    start = target_date.replace(
        hour=0,
        minute=0,
        second=0,
        microsecond=0,
    )

    end = start + timedelta(days=1) - timedelta(seconds=1)

    return int(start.timestamp()), int(end.timestamp())