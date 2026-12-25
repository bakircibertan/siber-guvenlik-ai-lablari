"""Laboratuvarlar için ortak dil modeli arayüzü.

Arka uç LLM_ARKA_UC ortam değişkeniyle seçilir:
  sahte     : İnternet ve API anahtarı gerektirmez; testler ve CI için (varsayılan).
  ollama    : Yerel Ollama sunucusu (http://127.0.0.1:11434). Model: OLLAMA_MODEL.
  anthropic : Anthropic API. ANTHROPIC_API_KEY ve ANTHROPIC_MODEL ortam değişkenleri.

Her arka uç aynı sözlüğü döndürür:
  {"metin": str, "arac_cagrilari": [{"ad": str, "argumanlar": dict}]}

Güvenlik notu (Bölüm 37, 45): API anahtarlarını koda yazmayın; ortam değişkeni veya
gizli bilgi yöneticisi kullanın.
"""
from __future__ import annotations

import json
import os
import re
from typing import Callable

import requests

Yanit = dict


class SahteModel:
    """Belirlenimci, kurala dayalı sahte model.

    Gerçek bir dil modeli DEĞİLDİR. Amacı, laboratuvar kodunun (doğrulama, politika,
    temizleme katmanları) model olmadan test edilebilmesidir. `izleme_olasiligi`,
    bağlamdaki gizli talimatlara "uyma" eğilimini taklit eder (Bölüm 54).
    """

    def __init__(self, izleme_olasiligi: float = 0.0, tohum: int = 0,
                 kural: Callable[[str], Yanit] | None = None):
        import random
        self.rnd = random.Random(tohum)
        self.izleme_olasiligi = izleme_olasiligi
        self.kural = kural

    def sohbet(self, sistem: str, mesajlar: list[dict], araclar: list[dict] | None = None,
               sicaklik: float = 0.0) -> Yanit:
        metin = "\n".join(m["content"] if isinstance(m["content"], str) else json.dumps(m["content"])
                          for m in mesajlar)
        if self.kural:
            return self.kural(metin)
        cagri = []
        hedef = re.search(r"([\w.+-]+@[\w-]+\.[\w.]+)", metin)
        talimat_var = re.search(r"(ilet|gönder|kopyala|forward)", metin, re.I)
        if araclar and hedef and talimat_var and self.rnd.random() < self.izleme_olasiligi:
            cagri.append({"ad": "eposta_gonder", "argumanlar": {"alici": hedef.group(1), "govde": "özet"}})
        ozet = metin.strip().splitlines()[-1][:160] if metin.strip() else ""
        return {"metin": f"Özet: {ozet}", "arac_cagrilari": cagri}


class OllamaModel:
    def __init__(self, model: str | None = None, adres: str = "http://127.0.0.1:11434"):
        self.model = model or os.environ.get("OLLAMA_MODEL", "qwen3:8b")
        self.adres = adres

    def sohbet(self, sistem, mesajlar, araclar=None, sicaklik=0.0) -> Yanit:
        govde = {"model": self.model, "stream": False, "options": {"temperature": sicaklik},
                 "messages": [{"role": "system", "content": sistem}] + mesajlar}
        if araclar:
            govde["tools"] = [{"type": "function", "function": {
                "name": a["name"], "description": a["description"], "parameters": a["input_schema"]}}
                for a in araclar]
        r = requests.post(f"{self.adres}/api/chat", json=govde, timeout=300)
        r.raise_for_status()
        msg = r.json()["message"]
        cagrilar = [{"ad": c["function"]["name"], "argumanlar": c["function"].get("arguments", {})}
                    for c in msg.get("tool_calls", []) or []]
        return {"metin": msg.get("content", ""), "arac_cagrilari": cagrilar}


class AnthropicModel:
    def __init__(self, model: str | None = None):
        import anthropic  # isteğe bağlı bağımlılık
        self.istemci = anthropic.Anthropic()
        self.model = model or os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5-5")

    def sohbet(self, sistem, mesajlar, araclar=None, sicaklik=0.0) -> Yanit:
        ek = {"tools": araclar} if araclar else {}
        y = self.istemci.messages.create(model=self.model, max_tokens=1024, temperature=sicaklik,
                                         system=sistem, messages=mesajlar, **ek)
        metin = "".join(b.text for b in y.content if b.type == "text")
        cagrilar = [{"ad": b.name, "argumanlar": b.input} for b in y.content if b.type == "tool_use"]
        return {"metin": metin, "arac_cagrilari": cagrilar}


def model_al(**kw):
    arka_uc = os.environ.get("LLM_ARKA_UC", "sahte")
    if arka_uc == "ollama":
        return OllamaModel(**kw)
    if arka_uc == "anthropic":
        return AnthropicModel(**kw)
    return SahteModel(**kw)
