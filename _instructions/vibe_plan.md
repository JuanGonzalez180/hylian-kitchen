# ⚙ HYLIAN KITCHEN COOKBOOK — VIBE CODING MASTER PROMPT

> Copia y pega este prompt completo en Cursor / Windsurf / Claude Code para que la IA construya el proyecto desde cero.

---

## PROMPT PRINCIPAL

```
Eres un desarrollador Full Stack senior experto en Clean Architecture, SOLID y patrones de diseño.
Vas a construir "Hylian Kitchen Cookbook", un sistema de gestión de recetas inspirado en
The Legend of Zelda: Breath of the Wild.

STACK:
- Frontend: Lit (Web Components nativos) + Vite
- Backend: Python / Django + Django REST Framework
- Base de datos: Neo4j (Graph DB) con neomodel
- Infraestructura: Docker + Docker Compose

ESTÉTICA: Sheikah Slate — fondo oscuro (#0A0F1A), acentos cian (#00D4FF), fuente monoespaciada,
iconos geométricos (◈ ◆ ▸ ▰), animaciones de "runa activándose".

RESPONSABLE: Juan Gonzalez

---

### LO QUE DEBES CONSTRUIR

Construye el proyecto COMPLETO en este orden, archivo por archivo, sin parar:

---

#### PASO 1 — Estructura base y Docker

Crea la siguiente estructura de directorios y archivos:

hylian-kitchen/
├── docker-compose.yml
├── .env.example
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── (apps Django)
├── frontend/
│   ├── Dockerfile
│   ├── package.json
│   └── src/
└── neo4j/
    └── seed/
        └── ingredients.cypher

docker-compose.yml debe tener 3 servicios:
- neo4j:5.18-community en puertos 7474 y 7687, con healthcheck, usuario neo4j / hylian_password
- backend Django en puerto 8000, que espera a neo4j con condition: service_healthy
- frontend Lit/Vite en puerto 3000

---

#### PASO 2 — Backend: Domain Layer

Crea los siguientes archivos en backend/apps/:

backend/apps/ingredients/domain/entities.py
- Dataclass Ingredient: id, name, description, rarity, icon, effects: list[Effect]
- Dataclass Effect: type (str), power (float), duration (int)

backend/apps/recipes/domain/entities.py
- Dataclass Recipe: id, name, is_unusual, custom_name, effects, ingredients, hearts_recovered
- Dataclass CookingResult: recipe, discovered_new (bool)

backend/apps/ingredients/domain/repositories.py
- Abstract class IngredientRepository con métodos: get_all(), get_by_id(), get_by_names()

backend/apps/recipes/domain/repositories.py
- Abstract class RecipeRepository con métodos: save(), get_all(), find_by_ingredients()

---

#### PASO 3 — Backend: Naming Strategy (Reto Vibe)

Crea backend/apps/recipes/domain/naming_strategies.py con:

- Abstract class NamingStrategy con método: generate(ingredients: list[str]) -> str
- Class NormalNamingStrategy: retorna nombre descriptivo basado en ingredientes dominantes
  Ejemplos: "Elixir Vigorizante", "Estofado de Carne Ahumada", "Sopa de Setas del Bosque"
- Class UnusualNamingStrategy: retorna nombre DIVERTIDO y absurdo cuando la mezcla es inusual
  Ejemplos: "Potaje del Guerrero Confundido", "Guiso Existencial de la Pradera",
            "Caldo Misterioso que Huele a Aventura", "Elixir del Bokoblin Arrepentido"
- Class NamingStrategyFactory: recibe is_unusual: bool, retorna la strategy correcta

Una mezcla es "inusual" cuando: combina partes de monstruo con frutas, o más de 3 categorías distintas.

---

#### PASO 4 — Backend: Validation Chain

Crea backend/apps/recipes/application/validation_chain.py con:

- Abstract class IngredientValidator con método validate(ingredients) -> ValidationResult
- Class MaxIngredientsValidator: máximo 5 ingredientes
- Class MinIngredientsValidator: mínimo 1 ingrediente
- Class DuplicateIngredientValidator: no repetidos
- Class EffectCompatibilityValidator: avisa si hay efectos contradictorios (ej: cold_resist + heat_resist)
- Encadenarlos con el patrón Chain of Responsibility

---

#### PASO 5 — Backend: Use Cases

Crea backend/apps/recipes/application/combine_ingredients.py con:

CombineIngredientsUseCase:
- Recibe lista de nombres de ingredientes
- Ejecuta la validation chain
- Calcula efectos combinados (suma powers, toma el mayor duration por tipo)
- Calcula hearts_recovered (0.5 por ingrediente de tipo health)
- Determina si es mezcla inusual
- Usa NamingStrategyFactory para generar nombre
- Guarda la receta en RecipeRepository
- Retorna CookingResult

Crea backend/apps/expedition/application/plan_expedition.py con:

PlanExpeditionUseCase:
- Recibe: goal (str con descripción del objetivo), available_ingredients (list[str])
- Mapea palabras clave del goal a effect types:
  "frío" / "nieve" / "montaña" → cold_resist
  "calor" / "desierto" / "volcán" → heat_resist
  "escalar" / "stamina" / "correr" → stamina_up
  "pelear" / "combate" / "enemigos" → attack_up
  "vida" / "corazones" → health
  "electricidad" / "lluvia" → shock_resist
- Consulta Neo4j para encontrar recetas que cubran esos efectos
- Retorna lista de recetas recomendadas ordenadas por score de cobertura

---

#### PASO 6 — Backend: Infrastructure (Neo4j)

Crea backend/apps/ingredients/infrastructure/neo4j_repository.py:
- Implementa IngredientRepository usando neomodel
- Neomodel models: IngredientNode, EffectNode con las relaciones HAS_EFFECT, BELONGS_TO, SYNERGIZES_WITH

Crea backend/apps/recipes/infrastructure/neo4j_repository.py:
- Implementa RecipeRepository usando neomodel
- Al guardar una receta, crea los nodos Recipe y sus relaciones REQUIRES y PRODUCES

---

#### PASO 7 — Backend: API (DRF)

Crea los siguientes endpoints:

GET  /api/ingredients/          → lista todos los ingredientes con sus efectos
GET  /api/ingredients/{id}/     → detalle de un ingrediente
POST /api/combine/              → body: { "ingredients": ["name1", "name2"] }
                                  response: CookingResult completo
GET  /api/recipes/              → lista recetas descubiertas, ordenadas por discovered_at desc
POST /api/recipes/{id}/save/    → marca receta como guardada en el libro
POST /api/expedition/plan/      → body: { "goal": "...", "available_ingredients": [...] }
                                  response: { recommended_recipes, effects_covered, missing_ingredients }

Configura CORS para aceptar http://localhost:3000.

---

#### PASO 8 — Backend: Seed Data

Crea backend/apps/core/management/commands/seed_ingredients.py:

Management command de Django que crea en Neo4j los siguientes 30 ingredientes de BOTW
con sus efectos correctos del juego original:

Ingredientes de VIDA: Apple (0.5♥), Hylian Herb (0.5♥), Hearty Radish (4♥ + hearty),
Raw Meat (1♥), Raw Prime Meat (2♥), Hyrule Bass (2♥), Hearty Bass (4♥ + hearty)

Ingredientes de STAMINA: Stamella Shroom (0.5♥ + stamina), Endura Carrot (stamina_up x2),
Fleet-Lotus Seeds (stamina_up), Swift Violet (speed_up)

Ingredientes de RESISTENCIA AL FRÍO: Spicy Pepper (cold_resist 1), Sunshroom (cold_resist + 0.5♥),
Warm Darner (cold_resist elixir), Shard of Dinraal's Fang (cold_resist 3)

Ingredientes de RESISTENCIA AL CALOR: Cool Safflina (heat_resist), Chillshroom (heat_resist + 0.5♥),
Winterwing Butterfly (heat_resist elixir)

Ingredientes de ATAQUE: Mighty Bananas (attack_up), Razorshroom (attack_up + 0.5♥),
Mighty Thistle (attack_up), Lynel Horn (attack_up 3)

Ingredientes de RESISTENCIA ELÉCTRICA: Electric Safflina (shock_resist),
Voltfin Trout (shock_resist + 1♥), Thunderwing Butterfly (shock_resist elixir)

Partes de monstruo (para mezclas inusuales): Bokoblin Horn, Moblin Horn,
Chuchu Jelly, Keese Eyeball, Lizalfos Tail

También crea neo4j/seed/ingredients.cypher con el equivalente en Cypher puro.

---

#### PASO 9 — Frontend: Setup y Estilos

Crea frontend/src/styles/sheikah.css con las CSS custom properties:

:root {
  --hkc-cyan: #00D4FF;
  --hkc-cyan-light: #B8F3FF;
  --hkc-cyan-dim: #005F7A;
  --hkc-bg: #0A0F1A;
  --hkc-bg-mid: #0D1B2E;
  --hkc-accent: #1A3A5C;
  --hkc-gray: #4A6080;
  --hkc-font: 'Courier New', Consolas, monospace;
  --hkc-danger: #FF4466;
  --hkc-success: #44FF88;
  --hkc-warning: #FFAA00;
}

Y los keyframes:
- sheikah-pulse: brilla en cian y vuelve (loop)
- rune-appear: aparece desde 0 con blur y sube (para resultados)
- scan-line: línea horizontal que barre de arriba a abajo (para loading)
- sheikah-glow: box-shadow pulsante en cian

---

#### PASO 10 — Frontend: Servicio API

Crea frontend/src/services/api.service.js:

Clase ApiService con métodos:
- getIngredients() → GET /api/ingredients/
- getIngredient(id) → GET /api/ingredients/{id}/
- combineIngredients(names[]) → POST /api/combine/
- getRecipes() → GET /api/recipes/
- saveRecipe(id) → POST /api/recipes/{id}/save/
- planExpedition(goal, availableIngredients) → POST /api/expedition/plan/

Manejo de errores con try/catch, retorna { data, error } siempre.
BASE_URL configurable via import.meta.env.VITE_API_URL (default: http://localhost:8000).

---

#### PASO 11 — Frontend: Componentes Lit

Crea los siguientes Web Components con Lit. TODOS deben tener la estética Sheikah Slate.

**hkc-sheikah-nav** (frontend/src/components/hkc-sheikah-nav.js)
- Barra superior con el logo "⚙ HYLIAN KITCHEN" en cian
- 3 tabs de navegación: "◈ COCINAR" | "◆ RECETARIO" | "▸ EXPEDICIÓN"
- Tab activo tiene borde inferior cian y glow
- Emite evento 'tab-change' con el tab seleccionado

**hkc-ingredient-picker** (frontend/src/components/hkc-ingredient-picker.js)
- Carga ingredientes desde la API al conectarse
- Grid de tarjetas de ingredientes (4 columnas en desktop, 2 en móvil)
- Cada tarjeta muestra: ícono emoji, nombre, efectos como chips de colores
- Al hacer click en una tarjeta la "selecciona" (borde cian animado + sheikah-pulse)
- Máximo 5 seleccionados a la vez
- Filtra por nombre (input de búsqueda estilo Sheikah)
- Emite evento 'ingredient-selected' con el ingredient cuando cambia la selección

**hkc-combine-station** (frontend/src/components/hkc-combine-station.js)
- Muestra los ingredientes seleccionados como slots (máx 5)
- Slots vacíos muestran "[ VACÍO ]" parpadeando
- Botón "◈ COCINAR" grande, deshabilitado si no hay ingredientes
- Al cocinar: muestra animación scan-line por 1.5s, luego muestra el resultado
- Si discovered_new: animación rune-appear con texto "¡ RECETA DESCUBIERTA !"
- Muestra el nombre de la receta, efectos y corazones recuperados
- Botón "◆ GUARDAR EN EL LIBRO" si la receta es nueva
- Botón "✕ LIMPIAR" para reiniciar

**hkc-effect-display** (frontend/src/components/hkc-effect-display.js)
- Recibe un array de effects como propiedad
- Renderiza cada efecto como un chip coloreado:
  health → verde (#44FF88)
  stamina_up → amarillo (#FFEE44)
  cold_resist → azul claro (#88DDFF)
  heat_resist → naranja (#FF8844)
  attack_up → rojo (#FF4466)
  shock_resist → amarillo eléctrico (#FFFF44)
  default → cian
- Muestra ícono + nombre del efecto + power como barras (1-3 puntos ●)

**hkc-recipe-book** (frontend/src/components/hkc-recipe-book.js)
- Carga recetas guardadas desde la API
- Muestra cada receta como una "página" de libro con estética manuscrita sobre fondo oscuro
- Cada receta muestra: nombre, ingredientes usados, efectos (via hkc-effect-display), corazones
- Las recetas inusuales tienen un badge especial "★ RECETA INUSUAL"
- Animación de "página que se abre" al hacer click en una receta para ver detalle
- Botón de refresh para recargar

**hkc-expedition-planner** (frontend/src/components/hkc-expedition-planner.js)
- Textarea estilo terminal para escribir el objetivo de la expedición
- Placeholder: "Describe tu objetivo... ej: Necesito sobrevivir en la cumbre de la Montaña de la Muerte"
- Checkbox list de ingredientes disponibles (carga desde API)
- Botón "▸ PLANEAR EXPEDICIÓN"
- Al recibir respuesta, muestra:
  - Título: "◈ PLAN DE EXPEDICIÓN GENERADO"
  - Lista de recetas recomendadas con sus efectos
  - Efectos cubiertos vs efectos que faltan
  - Ingredientes necesarios en total
  - Animación rune-appear para todo el resultado

---

#### PASO 12 — Frontend: App principal

Crea frontend/src/components/hkc-app.js:
- Componente raíz que contiene hkc-sheikah-nav
- Maneja el estado de navegación (tab activo)
- Muestra/oculta vistas según el tab: COCINAR (picker + station), RECETARIO, EXPEDICIÓN
- Fondo oscuro con patrón geométrico sutil (SVG inline o CSS background)

Crea frontend/src/index.html:
- Meta charset y viewport
- Import de sheikah.css
- Título: "⚙ Hylian Kitchen Cookbook"
- Solo <hkc-app></hkc-app> en el body

Crea frontend/src/main.js:
- Importa todos los componentes
- Importa estilos globales

---

#### PASO 13 — Configuración Django

Crea backend/config/settings/base.py con:
- INSTALLED_APPS incluyendo rest_framework, corsheaders, y las apps creadas
- Configuración de neomodel con NEO4J_BOLT_URL, NEO4J_USERNAME, NEO4J_PASSWORD desde env
- CORS_ALLOWED_ORIGINS desde env
- REST_FRAMEWORK con DEFAULT_RENDERER_CLASSES para JSON

Crea backend/config/urls.py con todas las rutas de la API.

---

#### PASO 14 — README.md

Crea README.md en la raíz con:

# ⚙ Hylian Kitchen Cookbook

Instrucciones claras:
1. Prerrequisitos: Docker Desktop, Docker Compose
2. Instalación: cp .env.example .env && docker-compose up --build
3. URLs: Frontend localhost:3000, API localhost:8000/api/, Neo4j localhost:7474
4. Credenciales Neo4j: neo4j / hylian_password
5. Cómo usar la app (breve descripción de cada sección)
6. Arquitectura (diagrama ASCII de capas)
7. Feature Adicional: Modo Expedición explicado

---

### RESTRICCIONES TÉCNICAS IMPORTANTES

1. El backend debe seguir Clean Architecture estricta: domain no importa nada de infrastructure ni de django
2. Los repositorios deben ser interfaces abstractas en domain, implementadas en infrastructure
3. Los Use Cases solo conocen las interfaces, nunca las implementaciones concretas (Dependency Inversion)
4. Los componentes Lit deben usar reactive properties (@property) y no manipular el DOM directamente
5. NINGÚN componente Lit debe tener lógica de negocio — todo va a través de api.service.js
6. Los estilos de cada componente Lit deben estar en static styles = css`...` dentro del componente
7. El seed de Neo4j debe ser idempotente (MERGE en vez de CREATE para no duplicar)
8. Todos los endpoints deben retornar errores descriptivos con el HTTP status code correcto

---

### ORDEN DE EJECUCIÓN

Construye en este orden exacto y NO pases al siguiente paso hasta terminar el anterior:

1. Estructura de directorios + docker-compose.yml + Dockerfiles + .env.example
2. requirements.txt + package.json + vite.config.js
3. Domain layer (entities + repository interfaces)
4. Naming strategies + Validation chain
5. Use Cases
6. Infrastructure (Neo4j repositories)
7. DRF Views + Serializers + URLs
8. Seed data (management command + cypher file)
9. Frontend styles + api.service.js
10. Componentes Lit (en el orden listado)
11. hkc-app.js + index.html + main.js
12. Django settings + urls.py
13. README.md
14. Verificación final: confirma que docker-compose up --build funciona correctamente

---

### VERIFICACIÓN FINAL

Antes de terminar, verifica que:
- [ ] docker-compose up --build levanta los 3 servicios sin errores
- [ ] GET http://localhost:8000/api/ingredients/ retorna JSON con los 30 ingredientes
- [ ] POST http://localhost:8000/api/combine/ con body {"ingredients": ["Spicy Pepper", "Raw Meat"]} retorna una receta
- [ ] POST http://localhost:8000/api/combine/ con body {"ingredients": ["Bokoblin Horn", "Apple", "Warm Darner"]} retorna una receta INUSUAL con nombre divertido
- [ ] http://localhost:3000 carga la interfaz Sheikah
- [ ] Se puede combinar ingredientes desde la UI y ver el resultado
- [ ] La sección Recetario muestra las recetas guardadas
- [ ] El Modo Expedición retorna un plan cuando se describe un objetivo

Si algo falla, corrígelo antes de terminar.
```

---

## PROMPTS DE SEGUIMIENTO

Si la IA se detiene o necesitas continuar en una nueva sesión, usa estos prompts de seguimiento:

### Si se detuvo en el backend:

```
Continúa construyendo el Hylian Kitchen Cookbook. Ya tienes la estructura base y el domain layer.
Ahora implementa: [nombra el paso donde se quedó según la lista de arriba].
Recuerda: Clean Architecture, SOLID, neomodel para Neo4j, estética Sheikah Slate.
```

### Si se detuvo en el frontend:

```
Continúa con los componentes Lit del Hylian Kitchen Cookbook.
Ya tienes el backend funcionando (Django + Neo4j en Docker).
Implementa ahora: [nombra el componente donde se quedó].
Recuerda: Lit 3.x, reactive properties, estilos Sheikah inline en static styles, sin lógica de negocio en componentes.
```

### Para el feature de Expedición específicamente:

```
Implementa el Modo Expedición del Hylian Kitchen Cookbook:
Backend: PlanExpeditionUseCase que mapea palabras del goal a effect types y consulta Neo4j
con Cypher para encontrar las mejores recetas que cubran esos efectos.
Frontend: hkc-expedition-planner con textarea de objetivo, checklist de ingredientes disponibles
y visualización del plan generado con animación rune-appear.
```

### Si hay errores de Neo4j/neomodel:

```
Hay un error de conexión con Neo4j. Verifica:
1. Que docker-compose tiene el healthcheck correcto en el servicio neo4j
2. Que backend/config/settings/base.py configura neomodel así:
   from neomodel import config
   config.DATABASE_URL = env('NEO4J_BOLT_URL') con usuario y password
3. Que el seed usa MERGE en vez de CREATE para ser idempotente
Corrígelo y vuelve a ejecutar docker-compose up --build
```

---

## NOTAS PARA EL EVALUADOR

Este proyecto aplica:

- **Clean Architecture** — 4 capas estrictas: domain, application, infrastructure, presentation
- **SOLID** — especialmente Dependency Inversion (repositorios como interfaces) y Open/Closed (strategies)
- **Patrones de diseño** — Strategy (naming), Chain of Responsibility (validación), Factory (strategies), Repository (persistencia)
- **Graph DB** — Neo4j con relaciones semánticas entre ingredientes, recetas y efectos
- **Web Components nativos** — Lit sin frameworks adicionales, encapsulación real con Shadow DOM
- **Docker-first** — ambiente 100% reproducible, sin dependencias locales

**Feature adicional: Modo Expedición** — usa el grafo de Neo4j para algo que una DB relacional haría muy difícil: encontrar el camino óptimo entre un objetivo humano y las recetas que lo satisfacen, aprovechando la naturaleza de grafo para traversal de efectos conectados.

---

_◈ Juan Gonzalez · Fractalia · Hylian Kitchen Cookbook ◈_
