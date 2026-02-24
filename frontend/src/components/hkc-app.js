import { LitElement, html, css } from 'lit';
import './hkc-sheikah-nav.js';
import './hkc-ingredient-picker.js';
import './hkc-combine-station.js';
import './hkc-recipe-book.js';
import './hkc-expedition-planner.js';

export class HkcApp extends LitElement {
  static styles = css`
    :host {
      display: block;
      min-height: 100vh;
      background: var(--hkc-bg);
      color: var(--hkc-cyan-light);
    }

    main {
      max-width: 1200px;
      margin: 0 auto;
      padding: 2rem;
    }

    .view {
      display: none;
      animation: rune-appear 0.5s ease-out;
    }

    .view.active {
      display: block;
    }

    .split-view {
      display: grid;
      grid-template-columns: 1fr 350px;
      gap: 2rem;
    }

    @media (max-width: 900px) {
      .split-view {
        grid-template-columns: 1fr;
      }
    }
  `;

  static properties = {
    activeTab: { type: String },
    selectedIngredients: { type: Array }
  };

  constructor() {
    super();
    this.activeTab = 'cook';
    this.selectedIngredients = [];
  }

  render() {
    return html`
      <hkc-sheikah-nav 
        .activeTab="${this.activeTab}"
        @tab-change="${e => this.activeTab = e.detail.tab}">
      </hkc-sheikah-nav>

      <main>
        <!-- COCINAR VIEW -->
        <div class="view ${this.activeTab === 'cook' ? 'active' : ''}">
          <div class="split-view">
            <hkc-ingredient-picker 
              .selectedIds="${this.selectedIngredients.map(i => i.id)}"
              @ingredient-selected="${this._handleIngredientSelected}">
            </hkc-ingredient-picker>
            
            <hkc-combine-station 
              .selectedIngredients="${this.selectedIngredients}"
              @clear-selection="${() => this.selectedIngredients = []}">
            </hkc-combine-station>
          </div>
        </div>

        <!-- RECETARIO VIEW -->
        <div class="view ${this.activeTab === 'recipes' ? 'active' : ''}">
          <hkc-recipe-book></hkc-recipe-book>
        </div>

        <!-- EXPEDICIÓN VIEW -->
        <div class="view ${this.activeTab === 'expedition' ? 'active' : ''}">
          <hkc-expedition-planner></hkc-expedition-planner>
        </div>
      </main>
    `;
  }

  _handleIngredientSelected(e) {
    this.selectedIngredients = e.detail.selected;
  }
}

customElements.define('hkc-app', HkcApp);
