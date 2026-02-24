import { LitElement, html, css } from 'lit';
import { apiService } from '../services/api.service.js';
import './hkc-effect-display.js';

export class HkcExpeditionPlanner extends LitElement {
  static styles = css`
    :host {
      display: block;
      padding: 2rem;
      max-width: 900px;
      margin: 0 auto;
    }

    .input-section {
      background: rgba(13, 27, 46, 0.5);
      border: 1px solid var(--hkc-cyan-dim);
      padding: 2rem;
      margin-bottom: 3rem;
    }

    textarea {
      width: 100%;
      height: 100px;
      background: var(--hkc-bg);
      border: 1px solid var(--hkc-cyan-dim);
      color: var(--hkc-cyan-light);
      padding: 1rem;
      font-family: var(--hkc-font);
      outline: none;
      resize: none;
      margin-bottom: 1.5rem;
    }

    textarea:focus {
      border-color: var(--hkc-cyan);
    }

    .ingredient-check-list {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
      gap: 0.5rem;
      margin-bottom: 1.5rem;
      max-height: 200px;
      overflow-y: auto;
      padding: 1rem;
      border: 1px solid rgba(0, 212, 255, 0.1);
    }

    .check-item {
      font-size: 0.8rem;
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }

    .result-section {
      animation: rune-appear 0.8s ease-out;
    }

    .header-glow {
      color: var(--hkc-cyan);
      text-shadow: 0 0 10px var(--hkc-cyan-dim);
      border-bottom: 1px solid var(--hkc-cyan);
      padding-bottom: 1rem;
      margin-bottom: 2rem;
      text-transform: uppercase;
    }

    .rec-card {
      border-left: 3px solid var(--hkc-cyan);
      background: rgba(0, 212, 255, 0.05);
      padding: 1rem;
      margin-bottom: 1rem;
    }
  `;

  static properties = {
    goal: { type: String },
    availableIngredients: { type: Array },
    inventory: { type: Array },
    plan: { type: Object },
    loading: { type: Boolean }
  };

  constructor() {
    super();
    this.goal = '';
    this.availableIngredients = [];
    this.inventory = [];
    this.plan = null;
    this.loading = false;
  }

  async connectedCallback() {
    super.connectedCallback();
    const { data } = await apiService.getIngredients();
    if (data) this.inventory = data;
  }

  render() {
    return html`
      <div class="input-section">
        <h3 style="color: var(--hkc-cyan); margin-top: 0">◈ OBJETIVO DE EXPEDICIÓN</h3>
        <textarea placeholder="Describe tu objetivo... ej: Necesito sobrevivir en la cumbre del Volcán de Eldin"
                  .value="${this.goal}"
                  @input="${e => this.goal = e.target.value}"></textarea>

        <h4 style="font-size: 0.8rem; color: var(--hkc-gray)">◆ INGREDIENTES EN TU BOLSA:</h4>
        <div class="ingredient-check-list">
          ${this.inventory.map(ing => html`
            <label class="check-item">
              <input type="checkbox" 
                     @change="${e => this._toggleIng(ing.name, e.target.checked)}">
              ${ing.icon} ${ing.name}
            </label>
          `)}
        </div>

        <button class="sheikah-button" @click="${this._plan}" ?disabled="${this.loading}">
          ${this.loading ? 'ANALIZANDO...' : '▸ PLANEAR EXPEDICIÓN'}
        </button>
      </div>

      ${this.plan ? html`
        <div class="result-section">
          <h2 class="header-glow">◈ PLAN DE EXPEDICIÓN GENERADO</h2>
          
          <div style="margin-bottom: 2rem">
            <h4 style="color: var(--hkc-cyan-light)">EFECTOS CUBIERTOS:</h4>
            <div style="display: flex; gap: 0.5rem">
              ${this.plan.effects_covered.map(e => html`
                <span class="sheikah-button" style="font-size: 0.6rem; padding: 2px 8px">${e}</span>
              `)}
            </div>
          </div>

          <h4 style="color: var(--hkc-cyan-light)">RECETAS RECOMENDADAS:</h4>
          ${this.plan.recommended_recipes.map(recipe => html`
            <div class="rec-card">
              <div style="font-weight: bold; color: var(--hkc-cyan)">${recipe.name}</div>
              <hkc-effect-display .effects="${recipe.effects}"></hkc-effect-display>
              <div style="font-size: 0.7rem; color: var(--hkc-gray); margin-top: 0.5rem">
                Usa: ${recipe.ingredients.join(', ')}
              </div>
            </div>
          `)}
        </div>
      ` : ''}
    `;
  }

  _toggleIng(name, checked) {
    if (checked) {
      this.availableIngredients = [...this.availableIngredients, name];
    } else {
      this.availableIngredients = this.availableIngredients.filter(n => n !== name);
    }
  }

  async _plan() {
    this.loading = true;
    this.plan = null;
    
    // Fake loading for effect
    await new Promise(r => setTimeout(r, 1000));
    
    const { data, error } = await apiService.planExpedition(this.goal, this.availableIngredients);
    this.loading = false;
    if (data) {
      this.plan = data;
    } else {
      alert(error);
    }
  }
}

customElements.define('hkc-expedition-planner', HkcExpeditionPlanner);
