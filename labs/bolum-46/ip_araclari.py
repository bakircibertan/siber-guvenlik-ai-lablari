"""Bölüm 46: Salt okunur, girdi doğrulamalı bir MCP sunucusu (stdio).

Çalıştırmak için: pip install mcp && python ip_araclari.py
Test için mantık `ip_bilgisi_hesapla` fonksiyonundadır; mcp paketi olmadan da test edilebilir.
"""
import ipaddress

ENGEL_LISTESI = {"203.0.113.45", "198.51.100.77"}       # gerçekte bir tehdit istihbaratı kaynağı
DOKUMANTASYON = [ipaddress.ip_network(n) for n in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24")]


def ip_bilgisi_hesapla(ip: str) -> dict:
    try:
        adres = ipaddress.ip_address(ip.strip())          # girdi doğrulama: model de hata yapabilir
    except ValueError:
        return {"hata": f"geçersiz IP adresi: {ip[:60]!r}"}
    return {
        "ip": str(adres), "surum": adres.version, "ozel_ag": adres.is_private,
        "dokumantasyon_araligi": any(adres in n for n in DOKUMANTASYON if n.version == adres.version),
        "engel_listesinde": str(adres) in ENGEL_LISTESI,
    }


if __name__ == "__main__":
    from mcp.server.fastmcp import FastMCP
    mcp = FastMCP("ip-araclari")

    @mcp.tool()
    def ip_bilgisi(ip: str) -> dict:
        """Bir IP adresini sınıflandırır ve kurum engelleme listesinde olup olmadığını söyler.
        Yalnızca okuma yapar; hiçbir sisteme bağlanmaz."""
        return ip_bilgisi_hesapla(ip)

    @mcp.resource("politika://engelleme")
    def engelleme_politikasi() -> str:
        """Kurumun IP engelleme politikası."""
        return "Engel listesindeki IP'lerle bağlantı kuran uç noktalar 15 dakika içinde incelenir."

    mcp.run()
