# ⚙ Hylian Kitchen Cookbook

Sistema de gestión de recetas inspirado en **The Legend of Zelda: Breath of the Wild**, construido con Arquitectura Limpia y estética Sheikah Slate.

## 🚀 Instalación Rápida

1. **Prerrequisitos**: Tener instalado [Docker Desktop](https://www.docker.com/products/docker-desktop/) y Docker Compose.
2. **Configurar Entorno**:
   ```bash
   cp .env.example .env
   ```
3. **Levantar el Sistema**:
   ```bash
   docker-compose up --build
   ```

## 🌐 URLs del Proyecto

- **Frontend**: [http://localhost:3000](http://localhost:3000) (Interfaz Sheikah)
- **API REST**: [http://localhost:8000/api/](http://localhost:8000/api/)
- **Gestión Neo4j**: [http://localhost:7474](http://localhost:7474) (neo4j / hylian_password)

## ◈ Cómo usar la App

- **COCINAR**: Selecciona hasta 5 ingredientes en el panel izquierdo y pulsa el botón central para descubrir nuevas recetas. ¡Cuidado con las mezclas inusuales!
- **RECETARIO**: Consulta todas las recetas que has guardado en la Piedra Sheikah.
- **EXPEDICIÓN**: Escribe un objetivo (ej: "necesito sobrevivir al frío") y la IA te recomendará las mejores recetas según tus ingredientes disponibles.

## 🏗 Arquitectura

El proyecto sigue **Clean Architecture** estrictamente:

```text
[ Presentation ]  -->  [ Application ]  -->  [ Domain ]
(DRF / Lit)           (Use Cases)          (Entities)
      |                     |                   ^
      +------> [ Infrastructure ] --------------+
               (Neo4j / Neomodel)
```

## ✨ Tecnologías

- **Frontend**: Lit (Web Components), Vite.
- **Backend**: Django, Django REST Framework.
- **Base de Datos**: Neo4j (Graph DB), Neomodel.
- **Infraestructura**: Docker & Docker Compose.

---

_◈ Proyecto desarrollado con Vibe Coding para Fractalia ◈_
