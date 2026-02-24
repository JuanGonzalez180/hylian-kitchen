# ⚙ HYLIAN KITCHEN COOKBOOK ⚙

### [ SHEIKAH SLATE INTERFACE — RECIPE MANAGEMENT SYSTEM ]

> **Proyecto:** Hylian Kitchen Cookbook
> **Examen:** Fractalia — Prueba Técnica Full Stack
> **Responsable:** Juan Gonzalez
> **Stack:** Lit + Django + Neo4j
> **Estimación:** 3 – 4 horas de desarrollo

---

## 1. VISIÓN GENERAL DEL PROYECTO

Sistema de gestión de recetas inspirado en The Legend of Zelda: Breath of the Wild. Permite combinar ingredientes para descubrir recetas, guardarlas en un libro de cocina y explorar sus efectos. La interfaz imita la Sheikah Slate con estética cian sobre fondo oscuro.

### Features Requeridos

- Catálogo de ingredientes con efectos (vida, stamina, resistencias, etc.)
- Motor de combinación: mezclar hasta 5 ingredientes → descubrir receta
- Generador de nombres divertidos para mezclas inusuales (Reto Vibe)
- Libro de recetas: guardar, listar y filtrar recetas descubiertas
- Visualización de efectos compuestos al combinar ingredientes

### Feature Adicional: Modo Expedición

- El usuario define un objetivo de exploración (ej: "resistir frío por 10 minutos")
- El sistema recomienda automáticamente la mejor combinación de recetas usando Neo4j Graph Traversal
- Muestra el inventario mínimo necesario de ingredientes para lograrlo
- Simula el efecto total acumulado de llevar X platos al inventario
- Estética: interfaz de "mochila de viaje" con indicadores de carga y duración

---

## 2. ARQUITECTURA TÉCNICA

### 2.1 Visión de Capas (Clean Architecture)

```
┌─────────────────────────────────────────────────────────┐
│  PRESENTATION LAYER  (Lit Web Components)               │
│  hkc-ingredient-picker · hkc-recipe-book · hkc-combine │
├─────────────────────────────────────────────────────────┤
│  API LAYER  (Django REST Framework)                     │
│  /api/ingredients  /api/combine  /api/recipes           │
│  /api/expedition (feature adicional)                    │
├─────────────────────────────────────────────────────────┤
│  APPLICATION LAYER  (Use Cases / Services)              │
│  CombineIngredients · DiscoverRecipe · NameDish         │
│  PlanExpedition                                         │
├─────────────────────────────────────────────────────────┤
│  DOMAIN LAYER  (Entities + Interfaces)                  │
│  Ingredient · Recipe · Effect · CookingResult           │
├─────────────────────────────────────────────────────────┤
│  INFRASTRUCTURE LAYER  (Neo4j + neomodel)               │
│  IngredientRepository · RecipeRepository                │
└─────────────────────────────────────────────────────────┘
```

### 2.2 Modelo de Datos — Neo4j Graph

```cypher
// Nodos
(:Ingredient {name, description, rarity, icon})
(:Recipe     {name, discovered_at, is_unusual, custom_name})
(:Effect     {type, power, duration})
(:Category   {name})  // Monster Parts, Fruits, Critters

// Relaciones
(:Ingredient)-[:HAS_EFFECT]->(:Effect)
(:Recipe)-[:REQUIRES {qty}]->(:Ingredient)
(:Recipe)-[:PRODUCES]->(:Effect)
(:Ingredient)-[:BELONGS_TO]->(:Category)
(:Ingredient)-[:SYNERGIZES_WITH]->(:Ingredient)
(:Recipe)-[:RECOMMENDED_FOR {score}]->(:Expedition)
```

### 2.3 Patrones de Diseño Aplicados

| Patrón             | Aplicación                                                          |
| ------------------ | ------------------------------------------------------------------- |
| **Strategy**       | Motor de naming: `NormalNamingStrategy` vs `UnusualNamingStrategy`  |
| **Repository**     | `IngredientRepository` / `RecipeRepository` (interfaz → Neo4j impl) |
| **Factory**        | `RecipeFactory`: construye `Recipe` desde lista de ingredientes     |
| **Chain of Resp.** | Validación: `MaxIngredients` → `DuplicateCheck` → `EffectCalc`      |
| **Observer**       | Lit reactive properties para actualizar UI en tiempo real           |
| **CQRS lite**      | Separar queries (consulta) de commands (combinación/guardado)       |

---

## 3. ESTRUCTURA DE DIRECTORIOS

```
hylian-kitchen/
├── docker-compose.yml
├── .env.example
├── backend/                          # Django
│   ├── Dockerfile
│   ├── manage.py
│   ├── config/
│   │   ├── settings/
│   │   │   ├── base.py
│   │   │   └── local.py
│   │   └── urls.py
│   └── apps/
│       ├── ingredients/              # Módulo ingredientes
│       │   ├── domain/
│       │   │   ├── entities.py       # Ingredient, Effect (dataclasses)
│       │   │   └── repositories.py   # Interfaces abstractas
│       │   ├── infrastructure/
│       │   │   └── neo4j_repository.py
│       │   ├── application/
│       │   │   └── use_cases.py
│       │   └── presentation/
│       │       ├── views.py          # DRF ViewSets
│       │       └── serializers.py
│       ├── recipes/                  # Módulo recetas
│       │   ├── domain/
│       │   │   ├── entities.py
│       │   │   ├── naming_strategies.py  # Strategy pattern
│       │   │   └── recipe_factory.py
│       │   ├── infrastructure/
│       │   ├── application/
│       │   │   └── combine_ingredients.py  # Use Case principal
│       │   └── presentation/
│       └── expedition/               # Feature adicional
│           ├── domain/
│           ├── application/
│           │   └── plan_expedition.py
│           └── presentation/
├── frontend/                         # Lit
│   ├── Dockerfile
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── index.html
│       ├── main.js
│       ├── services/
│       │   └── api.service.js
│       └── components/
│           ├── hkc-app.js
│           ├── hkc-sheikah-nav.js
│           ├── hkc-ingredient-picker.js
│           ├── hkc-combine-station.js
│           ├── hkc-recipe-book.js
│           ├── hkc-effect-display.js
│           └── hkc-expedition-planner.js
└── neo4j/
    └── seed/
        └── ingredients.cypher        # Datos iniciales BOTW
```

---

## 4. PLAN DE TRABAJO — 3.5 HORAS

| Fase | Módulo / Tarea                                                          | Duración | Prioridad  |
| ---- | ----------------------------------------------------------------------- | -------- | ---------- |
| F0   | Setup: Docker Compose + Neo4j + Django + Lit boilerplate                | 20 min   | 🔴 CRÍTICO |
| F0   | Seed: Cypher script con 30 ingredientes de BOTW en Neo4j                | 10 min   | 🔴 CRÍTICO |
| F1   | Backend — Domain: `Ingredient`, `Recipe`, `Effect` entities (dataclass) | 15 min   | 🔴 CRÍTICO |
| F1   | Backend — Infrastructure: Neo4j Repository impl (neomodel)              | 20 min   | 🔴 CRÍTICO |
| F1   | Backend — Use Case: `CombineIngredients` + `ValidationChain`            | 20 min   | 🔴 CRÍTICO |
| F1   | Backend — Strategy: `NamingStrategy` (normal vs unusual)                | 15 min   | 🟡 ALTO    |
| F1   | Backend — DRF: endpoints `/ingredients`, `/combine`, `/recipes`         | 20 min   | 🔴 CRÍTICO |
| F2   | Frontend — `hkc-ingredient-picker`: grid con íconos Sheikah             | 20 min   | 🔴 CRÍTICO |
| F2   | Frontend — `hkc-combine-station`: click + botón cocinar                 | 20 min   | 🔴 CRÍTICO |
| F2   | Frontend — `hkc-recipe-book`: lista de recetas descubiertas             | 20 min   | 🔴 CRÍTICO |
| F2   | Frontend — `hkc-effect-display`: chips de efectos con iconos            | 15 min   | 🟡 ALTO    |
| F3   | Feature Adicional — Backend: `PlanExpedition` use case + endpoint       | 20 min   | 🟡 ALTO    |
| F3   | Feature Adicional — Frontend: `hkc-expedition-planner` component        | 20 min   | 🟡 ALTO    |
| F4   | Polish: animaciones Sheikah, responsive, seed completo                  | 15 min   | 🟢 MEDIO   |
| F4   | README.md + verificación final `docker-compose up`                      | 10 min   | 🟡 ALTO    |

> **Total estimado: ~3h 30min** — Si el tiempo aprieta, sacrificar F4 polish. El feature de Expedición (F3) es diferenciador, priorizar sobre animaciones.

---

## 5. CONFIGURACIÓN LOCAL CON DOCKER

### 5.1 `docker-compose.yml`

```yaml
version: "3.9"
services:
  neo4j:
    image: neo4j:5.18-community
    ports:
      - "7474:7474" # Neo4j Browser
      - "7687:7687" # Bolt protocol
    environment:
      NEO4J_AUTH: neo4j/hylian_password
      NEO4J_PLUGINS: '["apoc"]'
    volumes:
      - neo4j_data:/data
      - ./neo4j/seed:/seed
    healthcheck:
      test:
        [
          "CMD",
          "cypher-shell",
          "-u",
          "neo4j",
          "-p",
          "hylian_password",
          "RETURN 1",
        ]
      interval: 10s
      timeout: 5s
      retries: 10

  backend:
    build: ./backend
    ports:
      - "8000:8000"
    env_file: .env
    volumes:
      - ./backend:/app
    depends_on:
      neo4j:
        condition: service_healthy
    command: >
      sh -c 'python manage.py migrate &&
             python manage.py seed_ingredients &&
             python manage.py runserver 0.0.0.0:8000'

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    volumes:
      - ./frontend/src:/app/src
    depends_on:
      - backend

volumes:
  neo4j_data:
```

### 5.2 `backend/Dockerfile`

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
```

### 5.3 `backend/requirements.txt`

```
django==5.0.6
djangorestframework==3.15.2
django-cors-headers==4.4.0
neomodel==5.3.2
python-dotenv==1.0.1
Faker==25.0.0
```

### 5.4 `frontend/Dockerfile`

```dockerfile
FROM node:20-alpine
WORKDIR /app
COPY package*.json .
RUN npm install
COPY . .
EXPOSE 3000
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0", "--port", "3000"]
```

### 5.5 `frontend/package.json`

```json
{
  "scripts": {
    "dev": "vite",
    "build": "vite build"
  },
  "dependencies": {
    "lit": "^3.1.4"
  },
  "devDependencies": {
    "vite": "^5.3.0"
  }
}
```

### 5.6 `.env.example`

```env
# Neo4j
NEO4J_BOLT_URL=bolt://neo4j:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=hylian_password

# Django
DJANGO_SECRET_KEY=your-secret-key-here
DJANGO_DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,backend
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

---

## 6. ENDPOINTS DE LA API

| Método | Endpoint                  | Descripción                              |
| ------ | ------------------------- | ---------------------------------------- |
| GET    | `/api/ingredients/`       | Lista todos los ingredientes con efectos |
| GET    | `/api/ingredients/{id}/`  | Detalle de un ingrediente                |
| POST   | `/api/combine/`           | Combinar lista de ingredientes → receta  |
| GET    | `/api/recipes/`           | Libro de recetas descubiertas            |
| POST   | `/api/recipes/{id}/save/` | Guardar receta en el libro               |
| POST   | `/api/expedition/plan/`   | Feature adicional: planear expedición    |

### POST `/api/combine/` — Request / Response

```json
// Request
{
  "ingredients": ["apple", "spicy_pepper", "bokoblin_horn"]
}

// Response — mezcla inusual
{
  "recipe_id": "uuid",
  "name": "Guiso Confundido del Guerrero Fallido",
  "is_unusual": true,
  "effects": [
    { "type": "attack_up", "power": 1, "duration": 150 },
    { "type": "spicy",     "power": 2, "duration": 210 }
  ],
  "hearts_recovered": 3.5,
  "discovered_new": true
}
```

---

## 7. COMPONENTES LIT — GUÍA DE IMPLEMENTACIÓN

### Convenciones

| Item              | Valor                                                      |
| ----------------- | ---------------------------------------------------------- |
| **Prefijo**       | `hkc-` (Hylian Kitchen Cookbook)                           |
| **Estado global** | Lit Context API                                            |
| **Estilos**       | CSS custom properties (`--hkc-cyan`, `--hkc-bg`, etc.)     |
| **API calls**     | `api.service.js` centralizado con fetch + error handling   |
| **Animaciones**   | CSS keyframes: `sheikah-pulse`, `scan-line`, `rune-appear` |

### Árbol de Componentes

```html
<hkc-app>
  <hkc-sheikah-nav />
  <!-- Navegación estilo Slate -->

  <!-- Vista: Combinación -->
  <hkc-ingredient-picker />
  <!-- Grid de ingredientes con filtros -->
  <hkc-combine-station>
    <!-- Slot de mezcla + botón cocinar -->
    <hkc-effect-display />
    <!-- Chips de efectos en preview -->
  </hkc-combine-station>

  <!-- Vista: Libro de Recetas -->
  <hkc-recipe-book />
  <!-- Lista/grid de recetas guardadas -->

  <!-- Vista: Expedición -->
  <hkc-expedition-planner />
  <!-- Input de objetivo + resultado -->
</hkc-app>
```

### CSS Custom Properties base

```css
:root {
  --hkc-cyan: #00d4ff;
  --hkc-cyan-light: #b8f3ff;
  --hkc-bg: #0a0f1a;
  --hkc-bg-mid: #0d1b2e;
  --hkc-accent: #1a3a5c;
  --hkc-gray: #4a6080;
  --hkc-font: "Courier New", Consolas, monospace;
}
```

---

## 8. FEATURE ADICIONAL — MODO EXPEDICIÓN

El usuario describe un objetivo de exploración en lenguaje natural (ej: _"Necesito escalar una montaña nevada sin morir de frío"_). El sistema usa Neo4j Graph Traversal para calcular la combinación óptima de recetas que maximice la cobertura de efectos necesarios con el menor número de ingredientes.

### Algoritmo — Cypher Query

```cypher
// Encontrar recetas que cubran los efectos objetivo
MATCH (r:Recipe)-[:PRODUCES]->(e:Effect)
WHERE e.type IN $target_effects
WITH r, collect(e.type) AS covered, sum(e.power) AS total_power
ORDER BY size(covered) DESC, total_power DESC
LIMIT 5
MATCH (r)-[:REQUIRES]->(i:Ingredient)
RETURN r.name, covered, collect(i.name) AS ingredients, total_power
```

### Flujo End-to-End

| Paso | Acción                                                                   |
| ---- | ------------------------------------------------------------------------ |
| 1    | Usuario escribe objetivo en `hkc-expedition-planner`                     |
| 2    | `POST /api/expedition/plan/` con `{ goal, available_ingredients }`       |
| 3    | Backend parsea el objetivo → extrae efectos requeridos                   |
| 4    | Cypher query en Neo4j → lista de recetas ordenadas por score             |
| 5    | Retorna plan: recetas recomendadas + ingredientes + efectos cubiertos    |
| 6    | Frontend muestra "mochila" visual con slots para cada receta recomendada |

---

## 9. DATOS SEMILLA — INGREDIENTES BOTW

Archivo: `neo4j/seed/ingredients.cypher` — ejecutado via management command `seed_ingredients` al iniciar el backend.

```cypher
// Ejemplo de estructura
CREATE (i:Ingredient {
  name: 'Spicy Pepper',
  description: 'Grows in cold regions. Adds heat when cooked.',
  rarity: 'common',
  icon: 'spicy_pepper.svg'
})-[:HAS_EFFECT]->(:Effect { type: 'cold_resist', power: 1, duration: 150 });

CREATE (:Ingredient { name: 'Hyrule Herb', rarity: 'common' })
  -[:HAS_EFFECT]->(:Effect { type: 'health', power: 0.5, duration: 0 });
```

**30 ingredientes sugeridos:** Spicy Pepper, Hyrule Herb, Raw Meat, Raw Prime Meat, Moblin Horn, Fleet-Lotus Seeds, Electric Safflina, Warm Darner, Blue Nightshade, Bright-Eyed Crab, Stamella Shroom, Hearty Radish, Mighty Bananas, Endura Carrot, Swift Violet, Fairy, Acorn, Chickaloo Tree Nut, Apple, Wildberry, Hylian Shroom, Razorshroom, Chillshroom, Sunshroom, Voltfin Trout, Chillfin Trout, Armored Carp, Hearty Bass, Ironshell Crab, Bokoblin Horn.

---

## 10. CHECKLIST DE ENTREGA

### 🔴 Crítico — Sin esto no hay entrega

- [ ] `docker-compose up --build` levanta todo sin errores
- [ ] Neo4j Browser accesible en `localhost:7474`
- [ ] API Django responde en `localhost:8000/api/`
- [ ] Frontend Lit carga en `localhost:3000`
- [ ] Se pueden seleccionar ingredientes y combinar
- [ ] Recetas inusuales reciben nombre divertido generado
- [ ] Libro de recetas guarda y muestra lo descubierto

### 🟡 Alto — Diferencia una entrega buena de una normal

- [ ] Feature Expedición funcional end-to-end
- [ ] Animaciones Sheikah Slate (pulse, scan, aparición de runas)
- [ ] Seed completo con 30 ingredientes de BOTW
- [ ] README con instrucciones de instalación claras
- [ ] CORS configurado correctamente frontend ↔ backend

### 🟢 Bonus — Puntos extra

- [ ] Sonidos al combinar (Web Audio API)
- [ ] Filtro de ingredientes por categoría / efecto
- [ ] Animación de "descubrimiento" al encontrar receta nueva
- [ ] Export del libro de recetas como JSON

---

## 11. COMANDOS DE DESARROLLO

```bash
# Primera vez
cp .env.example .env
docker-compose up --build

# Subsecuentes
docker-compose up

# Solo backend + DB (sin frontend)
docker-compose up neo4j backend

# Logs en tiempo real
docker-compose logs -f backend

# Entrar al contenedor backend
docker-compose exec backend bash

# Correr seed manualmente
python manage.py seed_ingredients

# Reset completo de la BD
docker-compose down -v && docker-compose up --build
```

### Neo4j Browser

```
URL:      http://localhost:7474
Usuario:  neo4j
Password: hylian_password

// Query de verificación
MATCH (n) RETURN labels(n), count(n) AS total
```

---

_◈ HYLIAN KITCHEN COOKBOOK · Juan Gonzalez · Fractalia · 2025 ◈_
_[ THE TRIFORCE OF CLEAN CODE: SOLID · DDD · PATTERNS ]_
