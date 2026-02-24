import { LitElement, html, css } from 'lit';

export class HkcEffectDisplay extends LitElement {
  static styles = css`
    :host {
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem;
    }

    .effect-chip {
      padding: 0.2rem 0.6rem;
      border-radius: 4px;
      font-size: 0.75rem;
      font-weight: bold;
      display: flex;
      align-items: center;
      gap: 0.3rem;
      border: 1px solid rgba(255, 255, 255, 0.2);
    }

    .power-dots {
      display: flex;
      gap: 2px;
    }

    .dot {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: currentColor;
    }

    .dot.dim {
      opacity: 0.3;
    }

    /* Colors from vibe plan */
    .health { background: #1a4d1a; color: #44FF88; }
    .stamina_up { background: #4d4d1a; color: #FFEE44; }
    .cold_resist { background: #1a3d4d; color: #88DDFF; }
    .heat_resist { background: #4d2d1a; color: #FF8844; }
    .attack_up { background: #4d1a1a; color: #FF4466; }
    .shock_resist { background: #4d4d1a; color: #FFFF44; }
    .default { background: #003d4d; color: #00D4FF; }
  `;

  static properties = {
    effects: { type: Array }
  };

  render() {
    if (!this.effects || !this.effects.length) return html``;

    return html`
      ${this.effects.map(effect => html`
        <div class="effect-chip ${this._getEffectClass(effect.type)}">
          <span>${this._getIcon(effect.type)} ${effect.type.toUpperCase()}</span>
          <div class="power-dots">
            ${Array.from({ length: 3 }).map((_, i) => html`
              <div class="dot ${i >= effect.power ? 'dim' : ''}"></div>
            `)}
          </div>
        </div>
      `)}
    `;
  }

  _getEffectClass(type) {
    const classes = ['health', 'stamina_up', 'cold_resist', 'heat_resist', 'attack_up', 'shock_resist'];
    return classes.includes(type) ? type : 'default';
  }

  _getIcon(type) {
    const icons = {
      health: '❤',
      stamina_up: '⚡',
      cold_resist: '❄',
      heat_resist: '☀',
      attack_up: '⚔',
      shock_resist: '⚡'
    };
    return icons[type] || '◈';
  }
}

customElements.define('hkc-effect-display', HkcEffectDisplay);
