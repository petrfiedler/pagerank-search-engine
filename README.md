# Search Engine with PageRank

This repository contains a full-stack search engine application implementing autonomous web crawling, inverted indexing, and document ranking based on network tree graph topology. 

It features a **Python (Flask)** backend handling matrix computations and a **Next.js** frontend for the search interface.

## Authors

*   **Petr Fiedler**
*   **Martin Beneš** (<benesm44@fit.cvut.cz>)

## Architecture and Ranking Methodology

The engine evaluates document relevance by combining textual similarity with a network topology metric. The ranking mechanism utilizes the following mathematical definitions:

1.  **Stochastic Matrix Transitions ($H$ and $S$)**: The web structure is modeled as a transition matrix $H$. To resolve absorbing nodes (pages without outlinks) and ensure stochasticity, the algorithm applies a systematic probability distribution: $S = H + \frac{1}{n} a e^\top$.
2.  **Irreducibility & Aperiodicity ($G$)**: To ensure the probability vector converges to a unique stationary distribution, the implementation uses the primitive matrix $G = \alpha S + (1 - \alpha) \frac{1}{n} e e^\top$, integrating a damping factor of $\alpha = 0.85$.
3.  **Sparse Matrix Interation**: Rather than operating on the dense matrix $G$, the algorithm evaluates the principal eigenvector iteratively under memory constraints by isolating the sparse components: $\pi_k = \alpha H^\top \pi_{k-1} + \dots$ 
4.  **Composite Score Formulation**: The final order of parsed query results is determined as a hybrid score integrating term occurrence index with the structural graph centrality (PageRank $\pi$).

## Structure

*   `app/client/`: Frontend application (Next.js, Tailwind CSS)
*   `app/engine/`: Backend application (Python, Flask)
    *   `Crawler.py`: Web crawler implementation
    *   `page_rank.py`: PageRank matrix computations and iterative solver
    *   `search.py`: Inverted index and search query resolution
    *   `__main__.py`: WSGI entry point for the backend
*   `report.pdf`: Academic reference defining the probability models and convergence constraints

## Getting Started

### Prerequisites

*   **Node.js** (v18 or higher)
*   **Python** (v3.8 or higher)
*   **pip**

### 1. Backend (Engine) Setup

Navigate to the `engine` directory:

```bash
cd engine
```

Install the required Python dependencies:

```bash
pip install -r requirements.txt
```

Start the backend server:

```bash
python __main__.py
```

The server will start on [http://localhost:5000](http://localhost:5000).

### 2. Frontend (Client) Setup

Open a new terminal and navigate to the `client` directory:

```bash
cd client
```

Install the Node.js dependencies:

```bash
npm install
# or
yarn install
```

Start the development server:

```bash
npm run dev
# or
yarn dev
```

The client application will be running at [http://localhost:3000](http://localhost:3000).
