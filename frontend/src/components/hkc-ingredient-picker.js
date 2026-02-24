import { LitElement, html, css } from 'lit';
import { apiService } from '../services/api.service.js';
import './hkc-effect-display.js';

export class HkcIngredientPicker extends LitElement {
  static styles = css`
    :host {
      display: block;
      padding: 1rem;
    }

    .search-bar {
      margin-bottom: 2rem;
      position: relative;
    }

    input {
      width: 100%;
      background: var(--hkc-bg-mid);
      border: 1px solid var(--hkc-cyan-dim);
      color: var(--hkc-cyan-light);
      padding: 0.8rem 1rem;
      font-family: var(--hkc-font);
      outline: none;
      transition: border-color 0.3s;
    }

    input:focus {
      border-color: var(--hkc-cyan);
      box-shadow: 0 0 10px var(--hkc-cyan-dim);
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
      gap: 1.5rem;
    }

    .card {
      background: rgba(26, 58, 92, 0.3);
      border: 1px solid var(--hkc-cyan-dim);
      padding: 1rem;
      cursor: pointer;
      transition: all 0.3s;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 0.5rem;
      min-height: 150px;
      text-align: center;
    }

    .card:hover {
      border-color: var(--hkc-cyan);
      background: rgba(26, 58, 92, 0.5);
      transform: translateY(-2px);
    }

    .card.selected {
      border-color: var(--hkc-cyan);
      background: rgba(0, 212, 255, 0.1);
      box-shadow: 0 0 15px var(--hkc-cyan-dim);
      animation: sheikah-pulse 2s infinite;
    }

    .icon {
      font-size: 2.5rem;
      margin-bottom: 0.5rem;
    }

    .name {
      font-weight: bold;
      color: var(--hkc-cyan-light);
      text-transform: uppercase;
      font-size: 0.85rem;
    }

    .rarity {
      font-size: 0.7rem;
      color: var(--hkc-gray);
      text-transform: uppercase;
    }
  `;

  static properties = {
    ingredients: { type: Array },
    selectedIds: { type: Array },
    filter: { type: String }
  };

  constructor() {
    super();
    this.ingredients = [];
    this.selectedIds = [];
    this.filter = '';
  }

  async connectedCallback() {
    super.connectedCallback();
    const { data, error } = await apiService.getIngredients();
    if (data) {
      this.ingredients = data;
    }
  }

  render() {
    const filtered = this.ingredients.filter(i => 
      i.name.toLowerCase().includes(this.filter.toLowerCase())
    );

    return html`
      <div class="search-bar">
        <input type="text" placeholder="◈ BUSCAR INGREDIENTE..." 
               @input="${e => this.filter = e.target.value}">
      </div>

      <div class="grid">
        ${filtered.map(ing => html`
          <div class="card ${this.selectedIds.includes(ing.id) ? 'selected' : ''}" 
               @click="${() => this._toggleSelection(ing)}">
            <div class="icon">${ing.icon}</div>
            <div class="name">${ing.name}</div>
            <div class="rarity">${ing.rarity}</div>
            <hkc-effect-display .effects="${ing.effects}"></hkc-effect-display>
          </div>
        `)}
      </div>
    `;
  }

  _toggleSelection(ing) {
    if (this.selectedIds.includes(ing.id)) {
      this.selectedIds = this.selectedIds.filter(id => id !== ing.id);
    } else if (this.selectedIds.length < 5) {
      this.selectedIds = [...this.selectedIds, ing.id];
    }
    
    this.dispatchEvent(new CustomEvent('ingredient-selected', {
      detail: { 
        selected: this.ingredients.filter(i => this.selectedIds.includes(i.id))
      },
      bubbles: true,
      composed: true
    }));
  }
}

customElements.define('hkc-ingredient-picker', HkcIngredientPicker);
