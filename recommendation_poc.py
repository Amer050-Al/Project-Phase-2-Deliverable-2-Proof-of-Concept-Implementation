# ==========================================================
# Phase 2: Proof of Concept - Recommendation System
# Data Structures Used:
# 1. Hash Table (Dictionary)
# 2. Graph (Adjacency List)
# ==========================================================

from collections import defaultdict


# ==========================================================
# 1. USER-PRODUCT STORAGE (HASH TABLE)
# ==========================================================

class UserProductStore:
    def __init__(self):
        # user_id -> set of products
        self.user_data = {}

    def add_user(self, user_id):
        if user_id not in self.user_data:
            self.user_data[user_id] = set()

    def add_interaction(self, user_id, product):
        self.add_user(user_id)
        self.user_data[user_id].add(product)

    def remove_interaction(self, user_id, product):
        if user_id in self.user_data:
            self.user_data[user_id].discard(product)

    def get_user_products(self, user_id):
        return self.user_data.get(user_id, set())


# ==========================================================
# 2. PRODUCT GRAPH (CO-OCCURRENCE GRAPH)
# ==========================================================

class ProductGraph:
    def __init__(self):
        # product -> {neighbor: weight}
        self.graph = defaultdict(dict)

    def add_edge(self, p1, p2):
        if p2 in self.graph[p1]:
            self.graph[p1][p2] += 1
        else:
            self.graph[p1][p2] = 1

        if p1 in self.graph[p2]:
            self.graph[p2][p1] += 1
        else:
            self.graph[p2][p1] = 1

    def build_from_user_data(self, user_data):
        for products in user_data.values():
            products = list(products)
            for i in range(len(products)):
                for j in range(i + 1, len(products)):
                    self.add_edge(products[i], products[j])

    def get_neighbors(self, product):
        return self.graph.get(product, {})


# ==========================================================
# 3. RECOMMENDATION ENGINE
# ==========================================================

class RecommendationEngine:
    def __init__(self, user_store, product_graph):
        self.user_store = user_store
        self.product_graph = product_graph

    def recommend(self, user_id, top_n=3):
        user_products = self.user_store.get_user_products(user_id)

        if not user_products:
            print(f"No data for user {user_id}")
            return []

        scores = defaultdict(int)

        # Traverse graph
        for product in user_products:
            neighbors = self.product_graph.get_neighbors(product)
            for neighbor, weight in neighbors.items():
                if neighbor not in user_products:
                    scores[neighbor] += weight

        # Sort recommendations
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

        return ranked[:top_n]


# ==========================================================
# 4. DEMONSTRATION + TEST CASES
# ==========================================================

def run_demo():
    print("=== Recommendation System PoC ===")

    # Initialize structures
    user_store = UserProductStore()
    product_graph = ProductGraph()

    # Add interactions (TEST DATA)
    user_store.add_interaction("U1", "Laptop")
    user_store.add_interaction("U1", "Mouse")
    user_store.add_interaction("U1", "Keyboard")

    user_store.add_interaction("U2", "Laptop")
    user_store.add_interaction("U2", "Mouse")

    user_store.add_interaction("U3", "Keyboard")
    user_store.add_interaction("U3", "Monitor")

    # Build graph
    product_graph.build_from_user_data(user_store.user_data)

    # Display graph
    print("\n--- Product Graph ---")
    for product, neighbors in product_graph.graph.items():
        print(product, "->", neighbors)

    # Recommendation engine
    engine = RecommendationEngine(user_store, product_graph)

    # Test 1: Normal case
    print("\n--- Recommendations for U2 ---")
    print(engine.recommend("U2"))

    # Test 2: Edge case (new user)
    print("\n--- Recommendations for New User ---")
    print(engine.recommend("U10"))

    # Test 3: After deletion
    user_store.remove_interaction("U1", "Mouse")
    product_graph = ProductGraph()
    product_graph.build_from_user_data(user_store.user_data)

    engine = RecommendationEngine(user_store, product_graph)

    print("\n--- Recommendations after update (U1) ---")
    print(engine.recommend("U1"))


# ==========================================================
# MAIN
# ==========================================================

if __name__ == "__main__":
    run_demo()
