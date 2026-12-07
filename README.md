
# 🌐 AWS re/Start · Módulo 3: Redes

VPC construida desde cero (sin asistente), con una subred pública y una privada, un servidor web en EC2 y práctica de troubleshooting provocando fallas a propósito.

**Servicios:** Amazon VPC · Subnets · Internet Gateway · Route Tables · Security Groups · NACL · EC2 · Elastic IP
**Herramientas:** Python (`ipaddress`) · `ip` · `curl` · `dig` · `ss` · `traceroute`

---

## 🏗️ Arquitectura

| Recurso         | Configuración                                     |
| --------------- | -------------------------------------------------- |
| VPC             | `10.0.0.0/16`                                    |
| Subred pública | `10.0.1.0/24` → ruta `0.0.0.0/0` hacia el IGW |
| Subred privada  | `10.0.2.0/24` → sin salida a internet           |
| EC2             | Amazon Linux + Apache, en la subred pública       |
| `web-sg`      | HTTP 80 abierto · SSH 22 solo desde mi IP         |

---

## 📐 Plan de direccionamiento

Lo calculé con [`subnets.py`](subnets.py):

```bash
python3 subnets.py 10.0.0.0/16 24 4
```

Un /24 tiene 256 IPs, pero AWS reserva 5 en cada subred (red, router `.1`, DNS `.2`, `.3` y broadcast), así que quedan **251 usables**.

---

## 🔑 Lo que aprendí

- **Qué hace pública a una subred:** que su tabla de rutas tenga `0.0.0.0/0` apuntando al Internet Gateway. El nombre no influye.
- **Por qué `ip addr` solo muestra la IP privada:** el IGW hace NAT 1:1, así que la instancia nunca "ve" su IP pública.
- **IP dinámica vs estática:** al detener e iniciar la instancia, la IP pública cambia. Con una Elastic IP se mantiene.

---

## 🛠️ Troubleshooting

| Falla provocada                       | Síntoma                                                  | Causa                                                              | Solución                                        |
| ------------------------------------- | --------------------------------------------------------- | ------------------------------------------------------------------ | ------------------------------------------------ |
| Sin ruta al IGW                       | Web en timeout e Instance Connect falla                   | La subred deja de tener salida a internet                          | Restaurar `0.0.0.0/0 → IGW`                   |
| SG sin puerto 80                      | Timeout, sin ningún mensaje de error                     | El SG descarta el tráfico en silencio                             | Volver a agregar la regla HTTP 80                |
| NACL que en salida solo permite el 80 | La página no carga aunque la entrada sí está permitida | La NACL es *stateless* y la respuesta sale por puertos efímeros | Permitir la salida a los puertos `1024–65535` |

📸 Evidencias en [`capturas/`](capturas/) · 📝 Detalle completo en [`notes/`](notes/)

---

## 🔄 Qué haría distinto

- Crear toda la VPC con **CloudFormation o Terraform** para poder recrearla en minutos.
- Agregar un **NAT Gateway** para que la subred privada pueda salir a internet sin quedar expuesta.

---

## 📂 Estructura

```
aws-restart-03-redes/
├── README.md
├── subnets.py
├── notes/        # apuntes detallados de cada tarea
└── capturas/     # evidencias de la consola y de las pruebas
```
