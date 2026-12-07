## Lab EC2 – Comandos de diagnóstico

| Comando                   | Qué muestra                 | Mi resultado                                                                   |
| ------------------------- | ---------------------------- | ------------------------------------------------------------------------------ |
| `ip addr`               | IP de las tarjetas de red    | `10.0.1.155/24` en `ens5` → solo IP **privada**                     |
| `ip route`              | Tabla de rutas               | `default via 10.0.1.1` → router de la VPC (base subred **+1**)        |
| `curl -s ifconfig.me`   | IP con la que me ve internet | `3.133.79.121` → IP **pública**                                      |
| `dig amazon.com`        | Resolución DNS              | `NOERROR`, responde `10.0.0.2:53` → DNS de la VPC (base VPC **+2**) |
| `sudo ss -tulpn`        | Puertos escuchando           | `:22` sshd (SSH) · `:80` httpd (Apache)                                   |
| `traceroute -n 8.8.8.8` | Saltos hasta internet        | 1er salto ≈ `10.0.1.1` (instalar: `sudo dnf install -y traceroute`)       |

## IP reservadas por AWS en cada subred

- `.0` → red
- `.1` → router de la VPC
- `.2` → DNS
- `.3` → reservada
- `.255` → broadcast (no se usa)

## Reto: ¿por qué `ip addr` no muestra la IP pública?

- La instancia **solo conoce su IP privada** (10.0.1.155).
- El **Internet Gateway hace NAT 1:1**:
  - Salida: 10.0.1.155 → 3.133.79.121
  - Entrada: 3.133.79.121 → 10.0.1.155
- Por eso: `ip addr` = privada | `curl ifconfig.me` = pública.


## NACL vs grupo de seguridad

El grupo de seguridad es stateful: recuerda las conexiones, así que si permito la entrada por el 80, la respuesta sale sola. La NACL es stateless: no recuerda nada y revisa la ida y la vuelta por separado. Por eso, además de permitir la entrada al puerto 80, tuve que permitir la salida a los puertos 1024-65535, que es por donde viaja la respuesta hacia el puerto temporal que abre el navegador del cliente. Si la salida solo permite el 80, la respuesta se bloquea y el navegador muestra ERR_CONNECTION_TIMED_OUT.
