import sys
sys.stdout.reconfigure(encoding='utf-8')
free_minutes = 15
first_hour = 20_000
next_hour = 15_000
daily_cap = 150_000
total_cars = 0
free_cars = 0
total_revenue = 0
max_fee = -1
max_plate = ""

while True:
    plate = input("پلاک:").strip()
    
    if plate == "end":
        break
    
    if not plate:
        print("پلاک نمی‌تواند خالی باشد")
        continue
    
    while True:
        text = input("مدت توقف به دقیقه:").strip()
        if text.isdecimal() and int(text) > 0:
            minutes = int(text)
            break
        print("لطفا عدد وارد کنید")
    
    if minutes <= free_minutes:
        fee = 0
    else:
        hours = (minutes + 59) // 60
        fee = first_hour + (hours - 1) * next_hour
        if fee > daily_cap:
            fee = daily_cap
    
    print(f"پلاک:{plate} | مدت:{minutes} دقیقه | کرایه:{fee} تومان")
    total_cars += 1
    total_revenue += fee
    
    if fee == 0:
        free_cars += 1
    
    if fee > max_fee:
        max_fee = fee
        max_plate = plate

if total_cars == 0:
    print("هیچ خودرویی ثبت نشد")
else:
    average = total_revenue / total_cars
    print()
    print("=" * 40)
    print("گزارش نهایی")
    print("=" * 40)
    print(f"تعداد خودروها:{total_cars}")
    print(f"خودروهای رایگان:{free_cars}")
    print(f"جمع درآمد:{total_revenue} تومان")
    print(f"بیشترین کرایه:{max_fee} تومان ({max_plate})")
    print(f"میانگین کرایه:{average:,.2f} تومان")