from enum import StrEnum
from typing import Dict
from typing import List


class BaseLanguage:
    class Enum(StrEnum):
        ZH = "ZH"  # Simplified Chinese
        ZH_TW = "ZH_TW"  # Traditional Chinese
        EN = "EN"  # English
        JA = "JA"  # Japanese
        KO = "KO"  # Korean
        RU = "RU"  # Russian
        AR = "AR"  # Arabic
        DE = "DE"  # German
        FR = "FR"  # French
        PL = "PL"  # Polish
        ES = "ES"  # Spanish
        IT = "IT"  # Italian
        PT = "PT"  # Portuguese
        HU = "HU"  # Hungarian
        TR = "TR"  # Turkish
        TH = "TH"  # Thai
        ID = "ID"  # Indonesian
        VI = "VI"  # Vietnamese

    LANGUAGE_NAMES: dict[Enum, dict[str, str]] = {
        Enum.ZH: {"zh": "簡體中文", "en": "Simplified Chinese (zh-Hans)"},
        Enum.ZH_TW: {"zh": "繁體中文", "en": "Traditional Chinese (zh-Hant)"},
        Enum.EN: {"zh": "英文", "en": "English (en)"},
        Enum.JA: {"zh": "日文", "en": "Japanese (ja)"},
        Enum.KO: {"zh": "韓文", "en": "Korean (ko)"},
        Enum.RU: {"zh": "俄文", "en": "Russian (ru)"},
        Enum.AR: {"zh": "阿拉伯文", "en": "Arabic (ar)"},
        Enum.DE: {"zh": "德文", "en": "German (de)"},
        Enum.FR: {"zh": "法文", "en": "French (fr)"},
        Enum.PL: {"zh": "波蘭文", "en": "Polish (pl)"},
        Enum.ES: {"zh": "西班牙文", "en": "Spanish (es)"},
        Enum.IT: {"zh": "義大利文", "en": "Italian (it)"},
        Enum.PT: {"zh": "葡萄牙文", "en": "Portuguese (pt)"},
        Enum.HU: {"zh": "匈牙利文", "en": "Hungarian (hu)"},
        Enum.TR: {"zh": "土耳其文", "en": "Turkish (tr)"},
        Enum.TH: {"zh": "泰文", "en": "Thai (th)"},
        Enum.ID: {"zh": "印尼文", "en": "Indonesian (id)"},
        Enum.VI: {"zh": "越南文", "en": "Vietnamese (vi)"},
    }

    @classmethod
    def _normalize(cls, language: Enum | str) -> Enum:
        if isinstance(language, cls.Enum):
            return language
        try:
            return cls.Enum(str(language))
        except Exception:
            return cls.Enum.EN

    @classmethod
    def is_cjk(cls, language: Enum | str) -> bool:
        lang = cls._normalize(language)
        return lang in (cls.Enum.ZH, cls.Enum.ZH_TW, cls.Enum.JA, cls.Enum.KO)

    @classmethod
    def get_name_zh(cls, language: Enum | str) -> str:
        lang = cls._normalize(language)
        return cls.LANGUAGE_NAMES.get(lang, {}).get("zh", lang.value)

    @classmethod
    def get_name_en(cls, language: Enum | str) -> str:
        lang = cls._normalize(language)
        return cls.LANGUAGE_NAMES.get(lang, {}).get("en", lang.value)

    @classmethod
    def get_languages(cls) -> List[Enum]:
        return list(cls.LANGUAGE_NAMES.keys())
