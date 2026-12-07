#!/usr/bin/env python3
"""Calculadora de subredes para planificar una VPC en AWS. Uso: python3 subnets.py 10.0.0.0/16 24 4"""

import ipaddress
import sys

def planificar(vpc_cidr: str, nuevo_prefijo: int, cantidad: int) -> None:
    vpc = ipaddress.ip_network(vpc_cidr)
    print(f"VPC: {vpc} | IPs totales: {vpc.num_addresses} | ¿Privada (RFC 1918)?: {vpc.is_private}\n")
    print(f"{'Subred':<18}{'Rango usable en AWS':<32}{'IPs usables':>12}")
    print("-" * 62)

    for i, subred in enumerate(vpc.subnets(new_prefix=nuevo_prefijo)):
        if i >= cantidad:
            break
        primera = subred.network_address + 4
        ultima = subred.broadcast_address - 1
        usables = subred.num_addresses - 5
        print(f"{str(subred):<18}{f'{primera} - {ultima}':<32}{usables:>12}")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Uso: python3 subnets.py <CIDR_VPC> <prefijo_subred> <cantidad>")
        sys.exit(1)
    planificar(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))