const BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

class ApiService {
  async fetchJson(endpoint, options = {}) {
    try {
      const response = await fetch(`${BASE_URL}${endpoint}`, {
        ...options,
        headers: {
          'Content-Type': 'application/json',
          ...options.headers,
        },
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || 'Network error');
      return { data, error: null };
    } catch (error) {
      console.error(`API Error on ${endpoint}:`, error);
      return { data: null, error: error.message };
    }
  }

  getIngredients() {
    return this.fetchJson('/api/ingredients/');
  }

  getIngredient(id) {
    return this.fetchJson(`/api/ingredients/${id}/`);
  }

  combineIngredients(names) {
    return this.fetchJson('/api/combine/', {
      method: 'POST',
      body: JSON.stringify({ ingredients: names }),
    });
  }

  getRecipes() {
    return this.fetchJson('/api/recipes/');
  }

  saveRecipe(id) {
    return this.fetchJson(`/api/recipes/${id}/save/`, {
      method: 'POST',
    });
  }

  planExpedition(goal, availableIngredients) {
    return this.fetchJson('/api/expedition/plan/', {
      method: 'POST',
      body: JSON.stringify({
        goal,
        available_ingredients: availableIngredients,
      }),
    });
  }
}

export const apiService = new ApiService();
