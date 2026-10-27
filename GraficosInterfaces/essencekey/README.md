# 🔐 EssenceKey

Gestor de contraseñas local, seguro y privado. Construido con **Python + Streamlit**.

## Requisitos

- Python 3.10+
- pip

## Instalación

```bash
cd essencekey
pip install -r requirements.txt
```

## Ejecutar

```bash
streamlit run app.py
```

Abre **http://localhost:8501** en tu navegador.

## Estructura

```
essencekey/
├── app.py                     # Entrada principal
├── requirements.txt
├── .streamlit/config.toml     # Tema oscuro
│
├── core/
│   ├── crypto.py              # Cifrado AES-256-GCM
│   ├── storage.py             # CRUD vault cifrado
│   ├── health_checker.py      # Evaluación de contraseñas
│   └── password_transformer.py # 3 estilos de transformación
│
├── views/
│   ├── dashboard.py           # Dashboard principal
│   ├── transformer.py         # Transformador de claves
│   ├── permissions.py         # Panel de permisos
│   ├── ghost_access.py        # Cuentas inactivas
│   └── stats.py               # Vidas Salvadas / métricas
│
└── components/
    ├── semaforo.py            # Indicador visual 🔴🟡🟢
    └── password_card.py       # Tarjeta de credencial
```

## 5 Leyes UX aplicadas

| Ley | Dónde |
|---|---|
| **Ley de Jakob** | Iconos familiares, flujo conocido de gestores populares |
| **Ley de Hick** | Transformador: exactamente 3 estilos, decisión en segundos |
| **Ley de Miller** | Dashboard: paginación de ≤7 ítems · Stats: grupos de ≤7 |
| **Ley de Fitts** | Botones CTA grandes y centrados en cada formulario |
| **Efecto Von Restorff** | Semáforo 🔴🟡🟢 destaca visualmente sobre el texto |

## Seguridad

- **AES-256-GCM** para cifrado del vault local
- **PBKDF2** con 260,000 iteraciones para derivar la clave maestra
- **Sin telemetría** — todo queda en tu equipo
- El archivo `data/vault.enc` es ilegible sin la contraseña maestra
