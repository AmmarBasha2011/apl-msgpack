Last updated: 2026-12-01

# مكتبة msgpack للغة APL

ترميز MessagePack. كلمات عربية للغة APL تلف حزمة Python الحقيقية `msgpack`.

## التثبيت

```
عمار مكتبة تحميل msgpack
```

أو من داخل مشروعك:

```apl
استورد msgpack
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `msgpack`، فلازم تكون متسطبة:

```
pip install msgpack
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 40، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ماسج_باك_باك` | `msgpack.pack` | دالة |
| `ماسج_باك_باكب` | `msgpack.packb` | دالة |
| `ماسج_باك_فالباك_باكير` | `msgpack.fallback.Packer` | دالة |
| `ماسج_باك_فالباك_باكير_باك` | `msgpack.fallback.Packer.pack` | دالة |
| `ماسج_باك_فالباك_باكير_باك_اري_هيدير` | `msgpack.fallback.Packer.pack_array_header` | دالة |
| `ماسج_باك_فالباك_باكير_باك_طبّق_أزواج` | `msgpack.fallback.Packer.pack_map_pairs` | دالة |
| `ماسج_باك_فالباك_باكير_باك_طبّق_هيدير` | `msgpack.fallback.Packer.pack_map_header` | دالة |
| `ماسج_باك_فالباك_باكير_باك_يكست_نوع` | `msgpack.fallback.Packer.pack_ext_type` | دالة |
| `ماسج_باك_فالباك_باكير_بايتات` | `msgpack.fallback.Packer.bytes` | دالة |
| `ماسج_باك_فالباك_باكير_جيتبوفير` | `msgpack.fallback.Packer.getbuffer` | دالة |
| `ماسج_باك_فالباك_باكير_ريسيت` | `msgpack.fallback.Packer.reset` | دالة |
| `ماسج_باك_فالباك_فروزينديكت` | `msgpack.fallback.frozendict` | دالة |
| `ماسج_باك_فالباك_نيوليست_هينت` | `msgpack.fallback.newlist_hint` | دالة |
| `ماسج_باك_فالباك_ونباكب` | `msgpack.fallback.unpackb` | دالة |
| `ماسج_باك_فالباك_ونباكير` | `msgpack.fallback.Unpacker` | دالة |
| `ماسج_باك_فالباك_ونباكير_اقرأ_اري_هيدير` | `msgpack.fallback.Unpacker.read_array_header` | دالة |
| `ماسج_باك_فالباك_ونباكير_اقرأ_بايتات` | `msgpack.fallback.Unpacker.read_bytes` | دالة |
| `ماسج_باك_فالباك_ونباكير_اقرأ_طبّق_هيدير` | `msgpack.fallback.Unpacker.read_map_header` | دالة |
| `ماسج_باك_فالباك_ونباكير_التالي` | `msgpack.fallback.Unpacker.next` | دالة |
| `ماسج_باك_فالباك_ونباكير_تيل` | `msgpack.fallback.Unpacker.tell` | دالة |
| `ماسج_باك_فالباك_ونباكير_سكيب` | `msgpack.fallback.Unpacker.skip` | دالة |
| `ماسج_باك_فالباك_ونباكير_فيد` | `msgpack.fallback.Unpacker.feed` | دالة |
| `ماسج_باك_فالباك_ونباكير_ونباك` | `msgpack.fallback.Unpacker.unpack` | دالة |
| `ماسج_باك_ونباك` | `msgpack.unpack` | دالة |
| `ماسج_باك_يكست_تيميستامب` | `msgpack.ext.Timestamp` | دالة |
| `ماسج_باك_يكست_تيميستامب_إلى_بايتات` | `msgpack.ext.Timestamp.to_bytes` | دالة |
| `ماسج_باك_يكست_تيميستامب_إلى_تاريخ_ووقت` | `msgpack.ext.Timestamp.to_datetime` | دالة |
| `ماسج_باك_يكست_تيميستامب_إلى_ونيكس` | `msgpack.ext.Timestamp.to_unix` | دالة |
| `ماسج_باك_يكست_تيميستامب_إلى_ونيكس_نانو` | `msgpack.ext.Timestamp.to_unix_nano` | دالة |
| `ماسج_باك_يكست_تيميستامب_فروم_بايتات` | `msgpack.ext.Timestamp.from_bytes` | دالة |
| `ماسج_باك_يكست_تيميستامب_فروم_تاريخ_ووقت` | `msgpack.ext.Timestamp.from_datetime` | دالة |
| `ماسج_باك_يكست_تيميستامب_فروم_ونيكس` | `msgpack.ext.Timestamp.from_unix` | دالة |
| `ماسج_باك_يكست_تيميستامب_فروم_ونيكس_نانو` | `msgpack.ext.Timestamp.from_unix_nano` | دالة |
| `ماسج_باك_يكست_يكست_نوع` | `msgpack.ext.ExtType` | دالة |
| `ماسج_باك_يكسيبتيونس_اوت_من_بيانات` | `msgpack.exceptions.OutOfData` | دالة |
| `ماسج_باك_يكسيبتيونس_بوفير_فول` | `msgpack.exceptions.BufferFull` | دالة |
| `ماسج_باك_يكسيبتيونس_ستاك_خطأ` | `msgpack.exceptions.StackError` | دالة |
| `ماسج_باك_يكسيبتيونس_فورمات_خطأ` | `msgpack.exceptions.FormatError` | دالة |
| `ماسج_باك_يكسيبتيونس_ونباك_استثناء` | `msgpack.exceptions.UnpackException` | دالة |
| `ماسج_باك_يكسيبتيونس_يكسترا_بيانات` | `msgpack.exceptions.ExtraData` | دالة |
| `ماسج_باك_فالباك_EX_READ_ARRAY_هيدير` | `msgpack.fallback.EX_READ_ARRAY_HEADER` | ثابت |
| `ماسج_باك_فالباك_EX_READ_MAP_هيدير` | `msgpack.fallback.EX_READ_MAP_HEADER` | ثابت |
| `ماسج_باك_فالباك_EX_SKIP` | `msgpack.fallback.EX_SKIP` | ثابت |
| `ماسج_باك_فالباك_EX_كونستروكت` | `msgpack.fallback.EX_CONSTRUCT` | ثابت |
| `ماسج_باك_فالباك_TYPE_ARRAY` | `msgpack.fallback.TYPE_ARRAY` | ثابت |
| `ماسج_باك_فالباك_TYPE_BIN` | `msgpack.fallback.TYPE_BIN` | ثابت |
| `ماسج_باك_فالباك_TYPE_EXT` | `msgpack.fallback.TYPE_EXT` | ثابت |
| `ماسج_باك_فالباك_TYPE_MAP` | `msgpack.fallback.TYPE_MAP` | ثابت |
| `ماسج_باك_فالباك_TYPE_RAW` | `msgpack.fallback.TYPE_RAW` | ثابت |
| `ماسج_باك_فالباك_TYPE_يميديات` | `msgpack.fallback.TYPE_IMMEDIATE` | ثابت |
| `ماسج_باك_فالباك_افتراضي_ريكورس_LIMIT` | `msgpack.fallback.DEFAULT_RECURSE_LIMIT` | ثابت |
