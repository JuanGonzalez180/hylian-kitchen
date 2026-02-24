import { LitElement, html, css } from 'lit';
import { apiService } from '../services/api.service.js';

export class HkcCombineStation extends LitElement {
  static styles = css`
    :host {
      display: block;
      padding: 2rem;
      background: rgba(13, 27, 46, 0.8);
      border: 1px solid var(--hkc-cyan-dim);
      max-width: 800px;
      margin: 0 auto;
    }

    .slots {
      display: flex;
      justify-content: center;
      gap: 1rem;
      margin-bottom: 2rem;
    }

    .slot {
      width: 80px;
      height: 80px;
      border: 2px dashed var(--hkc-cyan-dim);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      font-size: 0.6rem;
      color: var(--hkc-gray);
      background: rgba(0, 0, 0, 0.3);
      position: relative;
    }

    .slot.filled {
      border-style: solid;
      border-color: var(--hkc-cyan);
      color: var(--hkc-cyan-light);
    }

    .slot-icon {
      font-size: 2rem;
    }

    .empty-text {
      animation: sheikah-pulse 1.5s infinite;
    }

    .actions {
      display: flex;
      justify-content: center;
      gap: 1rem;
    }

    .result-container {
      margin-top: 2rem;
      padding: 2rem;
      border: 1px solid var(--hkc-cyan);
      background: rgba(0, 212, 255, 0.05);
      animation: rune-appear 0.6s ease-out;
      text-align: center;
    }

    .new-badge {
      color: var(--hkc-success);
      font-weight: bold;
      letter-spacing: 2px;
      margin-bottom: 1rem;
      display: block;
    }

    .recipe-name {
      font-size: 1.5rem;
      color: var(--hkc-cyan);
      margin-bottom: 1rem;
      text-transform: uppercase;
    }

    .loading-overlay {
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: rgba(10, 15, 26, 0.9);
      display: flex;
      align-items: center;
      justify-content: center;
      z-index: 10;
    }

    .scan-line {
      position: absolute;
      width: 100%;
      height: 2px;
      background: var(--hkc-cyan);
      top: 0;
      animation: scan-line 1.5s linear infinite;
    }
  `;

  static properties = {
    selectedIngredients: { type: Array },
    isCooking: { type: Boolean },
    result: { type: Object }
  };

  constructor() {
    super();
    this.selectedIngredients = [];
    this.isCooking = false;
    this.result = null;
  }

  render() {
    return html`
      <div class="slots">
        ${Array.from({ length: 5 }).map((_, i) => {
          const ing = this.selectedIngredients[i];
          return html`
            <div class="slot ${ing ? 'filled' : ''}">
              ${ing 
                ? html`<span class="slot-icon">${ing.icon}</span><span style="font-size: 0.5rem">${ing.name}</span>`
                : html`<span class="empty-text">[ VACÍO ]</span>`}
            </div>
          `;
        })}
      </div>

      <div class="actions">
        <button class="sheikah-button" 
                @click="${this._cook}" 
                ?disabled="${this.selectedIngredients.length === 0 || this.isCooking}">
          ◈ COCINAR
        </button>
        <button class="sheikah-button" 
                style="border-color: var(--hkc-gray); color: var(--hkc-gray)"
                @click="${this._clear}">
          ✕ LIMPIAR
        </button>
      </div>

      ${this.isCooking ? html`
        <div class="result-container" style="position: relative; height: 100px;">
          <div class="scan-line"></div>
          <div class="empty-text">ANALIZANDO COMPONENTES...</div>
        </div>
      ` : ''}

      ${this.result ? html`
        <div class="result-container">
          ${this.result.discovered_new ? html`<span class="new-badge">¡ RECETA DESCUBIERTA !</span>` : ''}
          <div class="recipe-name">${this.result.recipe.name}</div>
          <div style="margin-bottom: 1rem">
            ${this.result.recipe.hearts_recovered > 0 ? html`💚 ${this.result.recipe.hearts_recovered} CORAZONES` : ''}
          </div>
          <hkc-effect-display .effects="${this.result.recipe.effects}"></hkc-effect-display>
          
          <div style="margin-top: 1.5rem">
            <button class="sheikah-button" @click="${() => this._save(this.result.recipe.id)}">
              ◆ GUARDAR EN EL LIBRO
            </button>
          </div>
        </div>
      ` : ''}
    `;
  }

  async _cook() {
    this.isCooking = true;
    this.result = null;
    
    // Artificial delay for Sheikah effect
    await new Promise(r => setTimeout(r, 1500));
    
    const names = this.selectedIngredients.map(i => i.name);
    const { data, error } = await apiService.combineIngredients(names);
    
    this.isCooking = false;
    if (data) {
      this.result = data;
    } else {
      alert(error);
    }
  }

  _clear() {
    this.selectedIngredients = [];
    this.result = null;
    this.dispatchEvent(new CustomEvent('clear-selection', { bubbles: true, composed: true }));
  }

  async _save(id) {
    const { data, error } = await apiService.saveRecipe(id);
    if (data) {
      alert("Receta registrada en la Piedra Sheikah.");
    }
  }
}

customElements.define('hkc-combine-station', HkcCombineStation);
