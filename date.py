
from datetime import datetime, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

IRAN_ZONE = ZoneInfo("Asia/Tehran")
UTC_ZONE = timezone.utc

TIMEZONES = {
    "UTC": "UTC",
    "GMT": "UTC",
    "EST": "America/New_York",
    "EDT": "America/New_York",
    "CST": "America/Chicago",
    "CDT": "America/Chicago",
    "MST": "America/Denver",
    "MDT": "America/Denver",
    "PST": "America/Los_Angeles",
    "PDT": "America/Los_Angeles",
    "BST": "Europe/London",
    "CET": "Europe/Paris",
    "CEST": "Europe/Paris",
    "JST": "Asia/Tokyo",
    "GST": "Asia/Dubai",
    "IRST": "Asia/Tehran"
}


def get_valid_date():
    while True:
        value = input("📅 تاریخ (YYYY-MM-DD): ").strip()

        try:
            return datetime.strptime(value, "%Y-%m-%d").date()

        except ValueError:
            print("❌ تاریخ نامعتبر است. دوباره تلاش کنید.\n")


def get_valid_time():
    while True:
        value = input("🕒 ساعت (HH:MM یا HH:MM:SS): ").strip()

        for fmt in ("%H:%M", "%H:%M:%S"):
            try:
                return datetime.strptime(value, fmt).time()

            except ValueError:
                continue

        print("❌ ساعت نامعتبر است. دوباره تلاش کنید.\n")


def get_valid_timezone():
    while True:
        value = input("🌍 مخفف timezone: ").strip().upper()

        if value in TIMEZONES:
            try:
                zone = ZoneInfo(TIMEZONES[value])
                return zone, value

            except ZoneInfoNotFoundError:
                print("❌ اطلاعات timezone در سیستم موجود نیست.")
                print("در ویندوز دستور زیر را اجرا کنید:")
                print("pip install tzdata\n")
                raise

        print("❌ مخفف timezone نامعتبر است.")
        print("مخفف‌های قابل قبول:")
        print(", ".join(TIMEZONES.keys()), "\n")


def local_to_utc(local_datetime, zone):
    candidates = []

    for fold in (0, 1):
        candidate = local_datetime.replace(
            tzinfo=zone,
            fold=fold
        )

        utc = candidate.astimezone(UTC_ZONE)

        converted_back = utc.astimezone(zone).replace(
            tzinfo=None
        )

        if converted_back == local_datetime:
            if utc not in candidates:
                candidates.append(utc)

    candidates.sort()

    if not candidates:
        raise ValueError(
            "این ساعت به دلیل تغییر ساعت تابستانی وجود ندارد."
        )

    if len(candidates) == 1:
        return candidates[0]

    print("\n⚠️ این ساعت دوبار در منطقه زمانی انتخاب‌شده رخ داده است.")
    print("لطفاً زمان موردنظر را انتخاب کنید:\n")

    for index, candidate in enumerate(candidates, 1):
        local_candidate = candidate.astimezone(zone)

        print(
            f"{index}) "
            f"{local_candidate.strftime('%Y-%m-%d %H:%M:%S %Z')} "
            f"(UTC{local_candidate.strftime('%z')})"
        )

    while True:
        choice = input("\nانتخاب (1/2): ").strip()

        if choice in ("1", "2"):
            return candidates[int(choice) - 1]

        print("❌ فقط عدد 1 یا 2 وارد کنید.")



def display_result(local_datetime, zone, zone_name, utc_datetime):
    iran_datetime = utc_datetime.astimezone(IRAN_ZONE)
    source_datetime = utc_datetime.astimezone(zone)

    print("\n" + "=" * 50)
    print("                  نتیجه")
    print("=" * 50)

    print(
        f"📅 زمان ورودی: "
        f"{local_datetime.strftime('%Y-%m-%d %H:%M:%S')}"
    )

    print(f"🌍 منطقه زمانی: {zone_name}")

    print(
        f"🕒 زمان محلی: "
        f"{source_datetime.strftime('%Y-%m-%d %H:%M:%S %Z')}"
    )

    print("-" * 50)

    print(
        f"🇮🇷 زمان ایران: "
        f"{iran_datetime.strftime('%Y-%m-%d %H:%M:%S')}"
    )

    print(f"🌍 منطقه زمانی: {iran_datetime.tzname()}")
    print(f"UTC Offset: {iran_datetime.strftime('%z')}")

    print("=" * 50)



def main():
    print("=" * 50)
    print("          تبدیل زمان به زمان ایران")
    print("=" * 50)

    print("\nمخفف‌های قابل قبول:")
    print(", ".join(TIMEZONES.keys()))

    print(
        "\nنکته: مخفف‌ها برای انتخاب منطقه زمانی هستند؛ "
        "تغییر ساعت تابستانی به‌صورت خودکار اعمال می‌شود."
    )

    while True:
        date_value = get_valid_date()
        time_value = get_valid_time()
        zone, zone_name = get_valid_timezone()

        local_datetime = datetime.combine(
            date_value,
            time_value
        )

        try:
            utc_datetime = local_to_utc(
                local_datetime,
                zone
            )

            display_result(
                local_datetime,
                zone,
                zone_name,
                utc_datetime
            )

        except ValueError as error:
            print(f"\n❌ {error}")
            print("لطفاً اطلاعات زمان را دوباره وارد کنید.\n")
            continue

        again = input(
            "\nزمان دیگری تبدیل کنید؟ (y/n): "
        ).strip().casefold()

        if again not in ("y", "yes", "بله", "b"):
            print("\nبرنامه پایان یافت.")
            break


if __name__ == "__main__":
    main()
