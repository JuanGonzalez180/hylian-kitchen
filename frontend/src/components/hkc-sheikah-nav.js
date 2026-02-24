import { LitElement, html, css } from 'lit';

export class HkcSheikahNav extends LitElement {
  static styles = css`
    :host {
      display: block;
      background: var(--hkc-bg-mid);
      border-bottom: 2px solid var(--hkc-cyan-dim);
      padding: 1rem 2rem;
    }
    
    .nav-container {
      display: flex;
      justify-content: space-between;
      align-items: center;
      max-width: 1200px;
      margin: 0 auto;
    }

    .logo {
      color: var(--hkc-cyan);
      font-size: 1.5rem;
      font-weight: bold;
      letter-spacing: 2px;
      animation: sheikah-pulse 3s infinite;
    }

    .tabs {
      display: flex;
      gap: 2rem;
    }

    .tab {
      color: var(--hkc-gray);
      cursor: pointer;
      text-transform: uppercase;
      font-size: 0.9rem;
      padding: 0.5rem 0;
      transition: all 0.3s;
      border-bottom: 2px solid transparent;
    }

    .tab:hover {
      color: var(--hkc-cyan-light);
    }

    .tab.active {
      color: var(--hkc-cyan);
      border-bottom-color: var(--hkc-cyan);
      text-shadow: 0 0 10px var(--hkc-cyan);
    }
  `;

  static properties = {
    activeTab: { type: String }
  };

  constructor() {
    super();
    this.activeTab = 'cook';
  }

  render() {
    return html`
      <div class="nav-container">
        <div class="logo">⚙ HYLIAN KITCHEN</div>
        <div class="tabs">
          <div class="tab ${this.activeTab === 'cook' ? 'active' : ''}" 
               @click="${() => this._changeTab('cook')}">
            ◈ COCINAR
          </div>
          <div class="tab ${this.activeTab === 'recipes' ? 'active' : ''}" 
               @click="${() => this._changeTab('recipes')}">
            ◆ RECETARIO
          </div>
          <div class="tab ${this.activeTab === 'expedition' ? 'active' : ''}" 
               @click="${() => this._changeTab('expedition')}">
            ▸ EXPEDICIÓN
          </div>
        </div>
      </div>
    `;
  }

  _changeTab(tab) {
    this.activeTab = tab;
    this.dispatchEvent(new CustomEvent('tab-change', {
      detail: { tab },
      bubbles: true,
      composed: true
    }));
  }
}

customElements.define('hkc-sheikah-nav', HkcSheikahNav);
