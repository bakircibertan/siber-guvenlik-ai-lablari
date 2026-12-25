"""Bölüm 15: Alt ağ hesaplayıcı."""
import argparse
import ipaddress


def hesapla(cidr: str) -> dict:
    ag = ipaddress.ip_network(cidr, strict=False)
    if ag.version == 4 and ag.prefixlen <= 30:
        ilk, son = ag.network_address + 1, ag.broadcast_address - 1
        kullanilabilir = ag.num_addresses - 2
    else:  # /31, /32 ve IPv6 için özel durumlar
        ilk, son = ag.network_address, ag[-1]
        kullanilabilir = ag.num_addresses
    return {
        "ag": str(ag.network_address), "onek": ag.prefixlen, "maske": str(ag.netmask),
        "yayin": str(ag.broadcast_address) if ag.version == 4 else "-",
        "ilk": str(ilk), "son": str(son), "kullanilabilir": kullanilabilir, "ozel": ag.is_private,
    }


def bol(cidr: str, yeni_onek: int) -> list[str]:
    return [str(a) for a in ipaddress.ip_network(cidr).subnets(new_prefix=yeni_onek)]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Alt ağ hesaplayıcı")
    ap.add_argument("cidr", help="örn. 192.168.10.0/26 veya 172.16.5.130/27")
    ap.add_argument("--bol", type=int, help="ağı bu öneke böl")
    a = ap.parse_args()
    for k, v in hesapla(a.cidr).items():
        print(f"{k:15} {v}")
    if a.bol:
        print("\n".join(bol(a.cidr, a.bol)))
