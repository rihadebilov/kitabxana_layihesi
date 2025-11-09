# kitabxana_layihesi
Sadə SQLite əsaslı kitabxana idarəetmə sistemi - Python.
# Kitabxana İdarəetmə Sistemi

Bu layihə, Python proqramlaşdırma dili və `sqlite3` modulundan istifadə edərək yaradılmış sadə bir konsol əsaslı kitabxana idarəetmə proqramıdır. Kitab məlumatları (`ad`, `müəllif`, `janr`, s.) `Kitabxana.db` adlı verilənlər bazasında saxlanılır.

## Əsas Xüsusiyyətlər

Proqram istifadəçiyə aşağıdakı əməliyyatları yerinə yetirməyə imkan verir:

| Əməliyyat Nömrəsi | Təsvir |
| :---: | :--- |
| **1** | Kitabxanadakı bütün kitabları göstərir. |
| **2** | Kitabın adını sorğulayır. |
| **3** | Yeni kitab əlavə edir. |
| **4** | Mövcud kitabı silir. |
| **5** | Təyin olunmuş kitabın çap sayını artırır. |
| **q** | Proqramdan çıxır. |

## Layihənin Strukturu

* **`kitabxana.py`**:
    * `Kitab` sinfi: Kitab obyektini yaradır.
    * `Kitabxana` sinfi: Verilənlər bazası (SQLite) ilə əlaqəni və bütün kitabxana əməliyyatlarını (əlavə etmə, silmə, sorğu, yeniləmə) idarə edir.
* **`run.py`**:
    * Əsas proqramı işə salır. İstifadəçi interfeysini və əməliyyat dövrəsini idarə edir.

## İstifadə Təlimatı

1.  Faylları ( `run.py` və `kitabxana.py`) eyni qovluqda saxlayın.
2.  Proqramı işə salın:
    ```bash
    python run.py
    ```
3.  Menyu göründükdə, müvafiq əməliyyat nömrəsini daxil edin.
