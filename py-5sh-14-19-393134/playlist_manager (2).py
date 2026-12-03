# برنامه مدیریت پلی‌لیست آهنگ
# برای اجرای این برنامه به Python 3.10 یا نسخه‌های جدیدتر نیاز دارید.

songs = []


def add_song():
    """دریافت اطلاعات و افزودن یک آهنگ به لیست."""
    print("\n--- افزودن آهنگ ---")
    singer = input("نام خواننده: ").strip()
    song_name = input("نام آهنگ: ").strip()
    genre = input("سبک آهنگ: ").strip()
    album = input("نام آلبوم: ").strip()

    if not singer or not song_name or not genre or not album:
        print("خطا: لطفاً همه اطلاعات آهنگ را وارد کنید.")
        return

    song = {
        "Singer": singer,
        "Song Name": song_name,
        "Genre": genre,
        "Album": album
    }
    songs.append(song)
    print("آهنگ با موفقیت به پلی‌لیست اضافه شد.")


def show_songs():
    """نمایش تمام آهنگ‌های ذخیره‌شده."""
    print("\n--- فهرست آهنگ‌ها ---")
    if len(songs) == 0:
        print("پلی‌لیست خالی است.")
        return

    for number, song in enumerate(songs, start=1):
        print(f"\nآهنگ شماره {number}")
        print("خواننده:", song["Singer"])
        print("نام آهنگ:", song["Song Name"])
        print("سبک:", song["Genre"])
        print("آلبوم:", song["Album"])


def find_song(song_name):
    """پیدا کردن آهنگ بر اساس نام؛ در صورت نبودن، مقدار None برمی‌گرداند."""
    for song in songs:
        if song["Song Name"].casefold() == song_name.casefold():
            return song
    return None


def search_song():
    """جست‌وجوی آهنگ بر اساس نام."""
    print("\n--- جست‌وجوی آهنگ ---")
    song_name = input("نام آهنگ موردنظر را وارد کنید: ").strip()

    if not song_name:
        print("نام آهنگ نمی‌تواند خالی باشد.")
        return

    song = find_song(song_name)
    found = song is not None

    if found == True:
        print("آهنگ پیدا شد:")
        print("خواننده:", song["Singer"])
        print("نام آهنگ:", song["Song Name"])
        print("سبک:", song["Genre"])
        print("آلبوم:", song["Album"])
    else:
        print("آهنگ موردنظر در پلی‌لیست وجود ندارد.")


def delete_song():
    """حذف آهنگ بر اساس نام."""
    print("\n--- حذف آهنگ ---")
    song_name = input("نام آهنگی را که می‌خواهید حذف کنید وارد کنید: ").strip()

    if not song_name:
        print("نام آهنگ نمی‌تواند خالی باشد.")
        return

    song = find_song(song_name)
    found = song is not None

    if found == True:
        songs.remove(song)
        print("آهنگ با موفقیت حذف شد.")
    else:
        print("آهنگ موردنظر پیدا نشد.")


def edit_song():
    """ویرایش اطلاعات آهنگ؛ ورودی خالی یعنی حفظ مقدار قبلی."""
    print("\n--- ویرایش آهنگ ---")
    song_name = input("نام آهنگی را که می‌خواهید ویرایش کنید وارد کنید: ").strip()

    if not song_name:
        print("نام آهنگ نمی‌تواند خالی باشد.")
        return

    song = find_song(song_name)
    found = song is not None

    if found == True:
        print("برای حفظ هر مقدار، ورودی همان بخش را خالی بگذارید.")
        singer = input(f"نام خواننده ({song['Singer']}): ").strip()
        new_name = input(f"نام آهنگ ({song['Song Name']}): ").strip()
        genre = input(f"سبک آهنگ ({song['Genre']}): ").strip()
        album = input(f"نام آلبوم ({song['Album']}): ").strip()

        if singer:
            song["Singer"] = singer
        if new_name:
            song["Song Name"] = new_name
        if genre:
            song["Genre"] = genre
        if album:
            song["Album"] = album

        print("اطلاعات آهنگ با موفقیت ویرایش شد.")
    else:
        print("آهنگ موردنظر پیدا نشد.")


# منوی اصلی برنامه
while True:
    print("\n========== مدیریت پلی‌لیست آهنگ ==========")
    print("1. Add    - اضافه کردن آهنگ")
    print("2. Show   - نمایش آهنگ‌ها")
    print("3. Delete - حذف آهنگ")
    print("4. Search - جست‌وجوی آهنگ")
    print("5. Edit   - ویرایش اطلاعات آهنگ")
    print("6. Exit   - خروج")

    choice = input("لطفاً شماره گزینه را وارد کنید: ").strip()

    match choice:
        case "1":
            add_song()
        case "2":
            show_songs()
        case "3":
            delete_song()
        case "4":
            search_song()
        case "5":
            edit_song()
        case "6":
            print("از برنامه مدیریت پلی‌لیست خارج شدید. خداحافظ!")
            break
        case _:
            print("گزینه نامعتبر است. لطفاً عددی بین 1 تا 6 وارد کنید.")
