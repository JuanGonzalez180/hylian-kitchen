# Plan de Implementación - Hylian Kitchen Cookbook

Este proyecto tiene como objetivo construir un sistema de gestión de recetas inspirado en "The Legend of Zelda: Breath of the Wild". Utiliza un stack moderno con Lit, Django y Neo4j.

## Cambios Propuestos

### [Componente] Infraestructura del Proyecto

Configurar la estructura de directorios base y el entorno Docker.

#### [NUEVO] docker-compose.yml

Define los servicios para `neo4j`, `backend` (Django) y `frontend` (Lit/Vite).

#### [NUEVO] .env.example

Define las variables de entorno necesarias para Neo4j y Django.

#### [NUEVO] backend/Dockerfile

#### [NUEVO] frontend/Dockerfile

---

### [Componente] Backend - Capa de Dominio

Implementar la lógica de negocio central siguiendo Arquitectura Limpia.

#### [NUEVO] backend/apps/ingredients/domain/entities.py

Dataclasses `Ingredient` y `Effect`.

#### [NUEVO] backend/apps/recipes/domain/entities.py

Dataclasses `Recipe` y `CookingResult`.

#### [NUEVO] backend/apps/ingredients/domain/repositories.py

Interfaz abstracta `IngredientRepository`.

#### [NUEVO] backend/apps/recipes/domain/repositories.py

Interfaz abstracta `RecipeRepository`.

---

### [Componente] Backend - Lógica de Aplicación

Implementar estrategias de nombramiento, validación y casos de uso.

#### [NUEVO] backend/apps/recipes/domain/naming_strategies.py

Implementación de `NamingStrategy` (Normal vs. Inusual).

#### [NUEVO] backend/apps/recipes/application/validation_chain.py

Lógica de validación de ingredientes usando Chain of Responsibility.

#### [NUEVO] backend/apps/recipes/application/combine_ingredients.py

`CombineIngredientsUseCase` para procesar combinaciones de ingredientes.

#### [NUEVO] backend/apps/expedition/application/plan_expedition.py

`PlanExpeditionUseCase` para recomendaciones de recetas basadas en objetivos.

---

### [Componente] Backend - Infraestructura y API

Implementar la persistencia con Neo4j y exponer endpoints vía DRF.

#### [NUEVO] backend/apps/ingredients/infrastructure/neo4j_repository.py

#### [NUEVO] backend/apps/recipes/infrastructure/neo4j_repository.py

#### [NUEVO] backend/apps/ingredients/views.py

#### [NUEVO] backend/apps/recipes/views.py

#### [NUEVO] backend/apps/expedition/views.py

---

### [Componente] Backend - Datos Iniciales (Seed)

#### [NUEVO] backend/apps/core/management/commands/seed_ingredients.py

#### [NUEVO] neo4j/seed/ingredients.cypher

---

### [Componente] Frontend - Estilos y Servicio

#### [NUEVO] frontend/src/styles/sheikah.css

#### [NUEVO] frontend/src/services/api.service.js

---

### [Componente] Frontend - Componentes Web (Lit)

#### [NUEVO] frontend/src/components/

- `hkc-sheikah-nav.js`
- `hkc-ingredient-picker.js`
- `hkc-combine-station.js`
- `hkc-effect-display.js`
- `hkc-recipe-book.js`
- `hkc-expedition-planner.js`
- `hkc-app.js`

---

## Plan de Verificación

### Pruebas Automatizadas

- No se solicitan pruebas automatizadas específicas, pero verificaré el build y los endpoints de la API manualmente usando `curl` o el navegador.
- Ejecutar `curl http://localhost:8000/api/ingredients/` para verificar los datos iniciales.

### Verificación Manual

1. **Build de Docker**: Ejecutar `docker-compose up --build` y asegurar que todos los contenedores inicien correctamente.
2. **Carga de Ingredientes**: Verificar que los 30 ingredientes estén presentes en Neo4j y accesibles vía API.
3. **Lógica de Cocina**: Combinar ingredientes en la UI y verificar que las mezclas normales resulten en nombres descriptivos y las mezclas inusuales en nombres divertidos.
4. **Modo Expedición**: Ingresar un objetivo como "Desierto" y verificar que se recomienden recetas de resistencia al calor.
5. **Recetario**: Guardar una receta y verificar que aparezca en la sección del recetario.
