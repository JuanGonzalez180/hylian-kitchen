import { LitElement, html, css } from 'lit';
import { apiService } from '../services/api.service.js';
import './hkc-effect-display.js';

export class HkcRecipeBook extends LitElement {
  static styles = css`
    :host {
      display: block;
      padding: 2rem;
    }

    .bookshelf {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
      gap: 2rem;
    }

    .recipe-card {
      background: var(--hkc-bg-mid);
      border: 1px solid var(--hkc-cyan-dim);
      padding: 1.5rem;
      position: relative;
      transition: all 0.3s;
      cursor: pointer;
    }

    .recipe-card:hover {
      border-color: var(--hkc-cyan);
      box-shadow: 0 0 15px var(--hkc-cyan-dim);
    }

    .title {
      font-size: 1.2rem;
      color: var(--hkc-cyan);
      margin-bottom: 0.5rem;
      text-transform: uppercase;
    }

    .unusual-badge {
      position: absolute;
      top: -10px;
      right: -10px;
      background: var(--hkc-warning);
      color: var(--hkc-bg);
      padding: 2px 8px;
      font-size: 0.6rem;
      font-weight: bold;
      transform: rotate(15deg);
    }

    .ingredients-list {
      margin: 1rem 0;
      font-size: 0.8rem;
      color: var(--hkc-gray);
    }

    .meta {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: 1rem;
      border-top: 1px solid rgba(0, 212, 255, 0.1);
      padding-top: 0.5rem;
    }

    .hearts {
      color: var(--hkc-success);
    }

    .empty {
      text-align: center;
      padding: 4rem;
      color: var(--hkc-gray);
      border: 1px dashed var(--hkc-cyan-dim);
    }
  `;

  static properties = {
    recipes: { type: Array }
  };

  constructor() {
    super();
    this.recipes = [];
  }

  async connectedCallback() {
    super.connectedCallback();
    this.refresh();
  }

  async refresh() {
    const { data, error } = await apiService.getRecipes();
    if (data) {
      this.recipes = data;
    }
  }

  render() {
    if (this.recipes.length === 0) {
      return html`
        <div class="empty">
          <p>◈ EL RECETARIO ESTÁ VACÍO ◈</p>
          <p style="font-size: 0.8rem">Comienza a cocinar en la estación para descubrir recetas.</p>
          <button class="sheikah-button" @click="${this.refresh}">ACTUALIZAR</button>
        </div>
      `;
    }

    return html`
      <div style="margin-bottom: 2rem; display: flex; justify-content: space-between;">
        <h2 style="color: var(--hkc-cyan)">◆ RECETARIO SHEIKAH</h2>
        <button class="sheikah-button" @click="${this.refresh}">REFRESCAR</button>
      </div>

      <div class="bookshelf">
        ${this.recipes.map(recipe => html`
          <div class="recipe-card">
            ${recipe.is_unusual ? html`<div class="unusual-badge">★ INUSUAL</div>` : ''}
            <div class="title">${recipe.name}</div>
            <div class="ingredients-list">
              ◈ [ ${recipe.ingredients.join(' | ')} ] ◈
            </div>
            <hkc-effect-display .effects="${recipe.effects}"></hkc-effect-display>
            <div class="meta">
              <span class="hearts">💚 ${recipe.hearts_recovered} HK</span>
            </div>
          </div>
        `)}
      </div>
    `;
  }
}

customElements.define('hkc-recipe-book', HkcRecipeBook);
