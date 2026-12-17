class Solution {
  public:
    vector<int> shortestPath(vector<vector<vector<int>>> &adj, int src, int dest) {
        int n = adj.size();

        // dist[u] = shortest distance from u to dest
        vector<int> dist(n + 1, INT_MAX);
        priority_queue<pair<int, int>, vector<pair<int, int>>,
                       greater<pair<int, int>>> pq;

        dist[dest] = 0;
        pq.push({0, dest});

        while (!pq.empty()) {
            auto [d, u] = pq.top();
            pq.pop();

            if (d > dist[u]) continue;        // stale heap entry

            for (auto &e : adj[u - 1]) {      // vertex u is stored at index u-1
                int v = e[0], w = e[1];
                if (d + w < dist[v]) {
                    dist[v] = d + w;
                    pq.push({dist[v], v});
                }
            }
        }

        if (dist[src] == INT_MAX) return {-1};

        // Choose the smallest next vertex that stays on a shortest path
        vector<int> path = {src};
        int u = src;

        while (u != dest) {
            int next = INT_MAX;
            for (auto &e : adj[u - 1]) {
                int v = e[0], w = e[1];
                if (dist[v] != INT_MAX && dist[v] + w == dist[u])
                    next = min(next, v);
            }
            u = next;
            path.push_back(u);
        }

        return path;
    }
};