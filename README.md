# مكتبة israel_bus_cli للغة APL

مكتبة israel_bus_cli للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `israel_bus_cli`.

## التثبيت

```
عمار مكتبة تحميل israel_bus_cli
```

أو من داخل مشروعك:

```apl
استورد israel_bus_cli
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `israel_bus_cli`، فلازم تكون متسطبة:

```
pip install israel-bus-cli
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 14، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسرايل_بوس_كلي_بوس_معلومات_جلب_أسطر_حسب_إيقاف` | `israel_bus_cli.bus_info.get_lines_by_stop` | دالة |
| `يسرايل_بوس_كلي_بوس_معلومات_جلب_ستوبس_نير_لوكاتيون` | `israel_bus_cli.bus_info.get_stops_near_location` | دالة |
| `يسرايل_بوس_كلي_بوس_معلومات_سيرتش_ادريس` | `israel_bus_cli.bus_info.search_address` | دالة |
| `يسرايل_بوس_كلي_بوس_معلومات_سيليكت_أسطر_حسب_رقم` | `israel_bus_cli.bus_info.select_lines_by_number` | دالة |
| `يسرايل_بوس_كلي_بوس_معلومات_فورمات_اريفال` | `israel_bus_cli.bus_info.format_arrival` | دالة |
| `يسرايل_بوس_كلي_بوس_معلومات_فورمات_سطر` | `israel_bus_cli.bus_info.format_line` | دالة |
| `يسرايل_بوس_كلي_بوس_معلومات_يكستراكت_إيقاف_اسم` | `israel_bus_cli.bus_info.extract_stop_name` | دالة |
| `يسرايل_بوس_كلي_بوس_معلومات_يكستراكت_إيقاف_يد` | `israel_bus_cli.bus_info.extract_stop_id` | دالة |
| `يسرايل_بوس_كلي_كلي_بارس_ارجس` | `israel_bus_cli.cli.parse_args` | دالة |
| `يسرايل_بوس_كلي_كلي_برومبت_ادريس` | `israel_bus_cli.cli.prompt_address` | دالة |
| `يسرايل_بوس_كلي_كلي_شو_أسطر_فور_إيقاف` | `israel_bus_cli.cli.show_lines_for_stop` | دالة |
| `يسرايل_بوس_كلي_كلي_قائمة_نيربي_ستوبس` | `israel_bus_cli.cli.list_nearby_stops` | دالة |
| `يسرايل_بوس_كلي_كلي_مين` | `israel_bus_cli.cli.main` | دالة |
| `يسرايل_بوس_كلي_كلي_ينتيراكتيف_مين` | `israel_bus_cli.cli.interactive_main` | دالة |
| `يسرايل_بوس_كلي_بوس_معلومات_نوميناتيم_USER_AGENT` | `israel_bus_cli.bus_info.NOMINATIM_USER_AGENT` | ثابت |
| `يسرايل_بوس_كلي_كلي_افتراضي_راديوس` | `israel_bus_cli.cli.DEFAULT_RADIUS` | ثابت |
