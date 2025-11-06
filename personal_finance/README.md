# personal_finance - Odoo 18 Addon (Generated)

Este addon contiene la estructura y código base para la Fase 1 (Core + Seguridad) del
Sistema de Finanzas Personales.

## Contenido

- Modelos: workspace, category, bank account, transaction, recurring models, budget
  line, audit log, tags.
- Vistas básicas y menús.
- Seguridad: groups, record rule y accesos en `ir.model.access.csv`.
- Cron job básico para generar transacciones recurrentes.
- Docker compose de ejemplo en la raíz del proyecto.

## Instalación rápida (local con docker)

1. Copia este addon a `addons/` en tu proyecto Odoo o monta `./personal_finance` en
   `/mnt/extra-addons`.
2. Levanta Odoo (ver `docker-compose.yml` incluido).
3. Activa el addon desde Apps.
