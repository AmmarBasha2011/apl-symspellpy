Last updated: 2026-12-05

# مكتبة symspellpy للغة APL

مكتبة symspellpy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `symspellpy`.

## التثبيت

```
عمار مكتبة تحميل symspellpy
```

أو من داخل مشروعك:

```apl
استورد symspellpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `symspellpy`، فلازم تكون متسطبة:

```
pip install symspellpy
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 38، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيمسبيلبي_بيكل_ميكسين_بيكل_ميكسين` | `symspellpy.pickle_mixin.PickleMixin` | دالة |
| `سيمسبيلبي_بيكل_ميكسين_بيكل_ميكسين_حمّل_بيكل` | `symspellpy.pickle_mixin.PickleMixin.load_pickle` | دالة |
| `سيمسبيلبي_بيكل_ميكسين_بيكل_ميكسين_ساف_بيكل` | `symspellpy.pickle_mixin.PickleMixin.save_pickle` | دالة |
| `سيمسبيلبي_سوجيست_عنصر_سوجيست_عنصر` | `symspellpy.suggest_item.SuggestItem` | دالة |
| `سيمسبيلبي_سوجيست_عنصر_سوجيست_عنصر_إنشاء_ويث_بروبابيليتي` | `symspellpy.suggest_item.SuggestItem.create_with_probability` | دالة |
| `سيمسبيلبي_سيمسبيلبي_سيم_سبيل` | `symspellpy.symspellpy.SymSpell` | دالة |
| `سيمسبيلبي_سيمسبيلبي_سيم_سبيل_إنشاء_ديكتيوناري` | `symspellpy.symspellpy.SymSpell.create_dictionary` | دالة |
| `سيمسبيلبي_سيمسبيلبي_سيم_سبيل_إنشاء_ديكتيوناري_ينتري` | `symspellpy.symspellpy.SymSpell.create_dictionary_entry` | دالة |
| `سيمسبيلبي_سيمسبيلبي_سيم_سبيل_احذف_ديكتيوناري_ينتري` | `symspellpy.symspellpy.SymSpell.delete_dictionary_entry` | دالة |
| `سيمسبيلبي_سيمسبيلبي_سيم_سبيل_حمّل_بيجرام_ديكتيوناري` | `symspellpy.symspellpy.SymSpell.load_bigram_dictionary` | دالة |
| `سيمسبيلبي_سيمسبيلبي_سيم_سبيل_حمّل_ديكتيوناري` | `symspellpy.symspellpy.SymSpell.load_dictionary` | دالة |
| `سيمسبيلبي_سيمسبيلبي_سيم_سبيل_كلمة_سيجمينتاتيون` | `symspellpy.symspellpy.SymSpell.word_segmentation` | دالة |
| `سيمسبيلبي_سيمسبيلبي_سيم_سبيل_لوكوب` | `symspellpy.symspellpy.SymSpell.lookup` | دالة |
| `سيمسبيلبي_سيمسبيلبي_سيم_سبيل_لوكوب_كومباوند` | `symspellpy.symspellpy.SymSpell.lookup_compound` | دالة |
| `سيمسبيلبي_فيربوسيتي_فيربوسيتي` | `symspellpy.verbosity.Verbosity` | دالة |
| `سيمسبيلبي_كومبوسيتيون_كومبوسيتيون` | `symspellpy.composition.Composition` | دالة |
| `سيمسبيلبي_كومبوسيتيون_كومبوسيتيون_إنشاء` | `symspellpy.composition.Composition.create` | دالة |
| `سيمسبيلبي_مجرد_ديستانك_كومبارير_مجرد_ديستانك_كومبارير` | `symspellpy.abstract_distance_comparer.AbstractDistanceComparer` | دالة |
| `سيمسبيلبي_مجرد_ديستانك_كومبارير_مجرد_ديستانك_كومبارير_ديستانك` | `symspellpy.abstract_distance_comparer.AbstractDistanceComparer.distance` | دالة |
| `سيمسبيلبي_هيلبيرس_إلى_سيميلاريتي` | `symspellpy.helpers.to_similarity` | دالة |
| `سيمسبيلبي_هيلبيرس_بارس_كلمات` | `symspellpy.helpers.parse_words` | دالة |
| `سيمسبيلبي_هيلبيرس_تري_بارس_صحيح_64` | `symspellpy.helpers.try_parse_int64` | دالة |
| `سيمسبيلبي_هيلبيرس_قاموس_IO` | `symspellpy.helpers.DictIO` | دالة |
| `سيمسبيلبي_هيلبيرس_كاس_ترانسفير_سيميلار` | `symspellpy.helpers.case_transfer_similar` | دالة |
| `سيمسبيلبي_هيلبيرس_كاس_ترانسفير_ماتشينج` | `symspellpy.helpers.case_transfer_matching` | دالة |
| `سيمسبيلبي_هيلبيرس_هل_اكرونيم` | `symspellpy.helpers.is_acronym` | دالة |
| `سيمسبيلبي_هيلبيرس_ينكريمينت_عدد` | `symspellpy.helpers.increment_count` | دالة |
| `سيمسبيلبي_يديتديستانك_داميراو_وسا` | `symspellpy.editdistance.DamerauOsa` | دالة |
| `سيمسبيلبي_يديتديستانك_داميراو_وسا_ديستانك` | `symspellpy.editdistance.DamerauOsa.distance` | دالة |
| `سيمسبيلبي_يديتديستانك_داميراو_وسا_فاست` | `symspellpy.editdistance.DamerauOsaFast` | دالة |
| `سيمسبيلبي_يديتديستانك_داميراو_وسا_فاست_ديستانك` | `symspellpy.editdistance.DamerauOsaFast.distance` | دالة |
| `سيمسبيلبي_يديتديستانك_ديستانك_الجوريثم` | `symspellpy.editdistance.DistanceAlgorithm` | دالة |
| `سيمسبيلبي_يديتديستانك_ليفينشتين` | `symspellpy.editdistance.Levenshtein` | دالة |
| `سيمسبيلبي_يديتديستانك_ليفينشتين_ديستانك` | `symspellpy.editdistance.Levenshtein.distance` | دالة |
| `سيمسبيلبي_يديتديستانك_ليفينشتين_فاست` | `symspellpy.editdistance.LevenshteinFast` | دالة |
| `سيمسبيلبي_يديتديستانك_ليفينشتين_فاست_ديستانك` | `symspellpy.editdistance.LevenshteinFast.distance` | دالة |
| `سيمسبيلبي_يديتديستانك_يديت_ديستانك` | `symspellpy.editdistance.EditDistance` | دالة |
| `سيمسبيلبي_يديتديستانك_يديت_ديستانك_كومبار` | `symspellpy.editdistance.EditDistance.compare` | دالة |
| `سيمسبيلبي_سيمسبيلبي_سيم_سبيل_N` | `symspellpy.symspellpy.SymSpell.N` | ثابت |
| `سيمسبيلبي_يديتديستانك_TYPE_تشيكينج` | `symspellpy.editdistance.TYPE_CHECKING` | ثابت |
