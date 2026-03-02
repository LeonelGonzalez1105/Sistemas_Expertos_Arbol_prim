import heapq
import networkx as nx
import matplotlib.pyplot as plt


red_hidraulica = {
    'Colonia_Centro': {'Sector_Norte': 4, 'Sector_Sur': 8},
    'Sector_Norte': {'Colonia_Centro': 4, 'Barrio_Antiguo': 8, 'Sector_Sur': 11},
    'Barrio_Antiguo': {'Sector_Norte': 8, 'Fraccionamiento_A': 7, 'Zona_Industrial': 4, 'Unidad_Deportiva': 2},
    'Fraccionamiento_A': {'Barrio_Antiguo': 7, 'Residencial_X': 9, 'Zona_Industrial': 14},
    'Residencial_X': {'Fraccionamiento_A': 9, 'Zona_Industrial': 10},
    'Zona_Industrial': {'Barrio_Antiguo': 4, 'Fraccionamiento_A': 14, 'Residencial_X': 10, 'Parque_Logistico': 2},
    'Parque_Logistico': {'Zona_Industrial': 2, 'Sector_Sur': 1, 'Unidad_Deportiva': 6},
    'Sector_Sur': {'Colonia_Centro': 8, 'Sector_Norte': 11, 'Parque_Logistico': 1, 'Unidad_Deportiva': 7},
    'Unidad_Deportiva': {'Barrio_Antiguo': 2, 'Parque_Logistico': 6, 'Sector_Sur': 7}
}

def graficar_estado_inicial(grafo_dict):
    print("\nGenerando mapa de conexiones potenciales...")
    print("Cierre la ventana para iniciar el calculo de optimizacion.")
    
    G = nx.Graph()
    for u, vecinos in grafo_dict.items():
        for v, peso in vecinos.items():
            G.add_edge(u, v, weight=peso)
            
    pos = nx.spring_layout(G, seed=10)
    plt.figure(figsize=(12, 8))
    
    nx.draw_networkx_nodes(G, pos, node_size=1500, node_color='#F0F0F0')
    nx.draw_networkx_edges(G, pos, width=1, alpha=0.5, edge_color='gray', style='dashed')
    nx.draw_networkx_labels(G, pos, font_size=8, font_weight="bold")
    
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=7)
    
    plt.title("Mapa Inicial: Todas las tuberias posibles y sus costos", fontsize=12)
    plt.axis('off')
    plt.show()

def algoritmo_prim_logica(grafo_dict, inicio):
    mst_aristas = []
    visitados = set()
    costo_total = 0
    min_heap = [(0, inicio, inicio)]
    
    print("\n--- EJECUTANDO OPTIMIZACION DE INFRAESTRUCTURA (PRIM) ---")
    
    while min_heap:
        peso, u, v = heapq.heappop(min_heap)
        
        if v in visitados:
            continue
            
        visitados.add(v)
        costo_total += peso
        
        if u != v:
            mst_aristas.append((u, v))
            print(f"Instalando tuberia: {u} <--> {v} | Costo: ${peso}k")

        for vecino, costo in grafo_dict[v].items():
            if vecino not in visitados:
                heapq.heappush(min_heap, (costo, v, vecino))
                
    return mst_aristas, costo_total

def graficar_resultado_final(grafo_dict, aristas_mst, costo_total):
    print("\nGenerando plano de instalacion optimo...")
    G = nx.Graph()
    for u, vecinos in grafo_dict.items():
        for v, peso in vecinos.items():
            G.add_edge(u, v, weight=peso)
            
    pos = nx.spring_layout(G, seed=10) 
    plt.figure(figsize=(12, 8))
    

    nx.draw_networkx_nodes(G, pos, node_size=1500, node_color='#F0F0F0')
    nx.draw_networkx_edges(G, pos, width=1, alpha=0.1, edge_color='gray')
    nx.draw_networkx_labels(G, pos, font_size=8, font_weight="bold")
    

    nodos_conectados = set()
    for u, v in aristas_mst:
        nodos_conectados.add(u)
        nodos_conectados.add(v)
        
    nx.draw_networkx_nodes(G, pos, nodelist=list(nodos_conectados), node_size=1500, node_color='#98FB98')
    nx.draw_networkx_edges(G, pos, edgelist=aristas_mst, width=4, edge_color='#2E8B57')
    
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)
    
    plt.title(f"Plan Maestro de Suministro Hidraulico\nPresupuesto Minimo Total: ${costo_total}k", fontsize=12)
    plt.axis('off')
    plt.savefig("plan_hidraulico_prim.png")
    plt.show()

if __name__ == "__main__":

    graficar_estado_inicial(red_hidraulica)
    

    mst, costo = algoritmo_prim_logica(red_hidraulica, 'Colonia_Centro')
    
    print(f"\nRESULTADO DE INGENIERIA: Inversion total requerida ${costo}k")
    

    graficar_resultado_final(red_hidraulica, mst, costo)