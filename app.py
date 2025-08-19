from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import uuid

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui'

cardapio = {
    '1': {
        'nome': 'Hambúrguer Clássico',
        'preco_base': 25.00,
        'descricao': 'Pão, carne, queijo, alface e tomate.',
        'imagem': 'https://upload.wikimedia.org/wikipedia/commons/thumb/4/47/Hamburger_%28black_bg%29.jpg/800px-Hamburger_%28black_bg%29.jpg',
        'categoria': 'Lanches',
        'ingredientes_padrao': ['Carne', 'Queijo', 'Alface', 'Tomate'],
        'ingredientes_opcionais': {'Bacon': 5.00, 'Cebola Caramelizada': 3.00, 'Ovo': 2.50}
    },
    '2': {
        'nome': 'Pizza Margherita',
        'preco_base': 40.00,
        'descricao': 'Molho de tomate, mussarela e manjericão.',
        'imagem': 'https://upload.wikimedia.org/wikipedia/commons/thumb/c/c8/Pizza_Margherita_della_pizzeria_da_Michele_in_Napoli.jpg/800px-Pizza_Margherita_della_pizzeria_da_Michele_in_Napoli.jpg',
        'categoria': 'Lanches',
        'ingredientes_padrao': ['Molho de Tomate', 'Mussarela', 'Manjericão'],
        'ingredientes_opcionais': {'Azeitona': 2.00, 'Tomate Seco': 4.00}
    },
    '3': {
        'nome': 'Salada Caesar',
        'preco_base': 30.00,
        'descricao': 'Alface, croutons, queijo parmesão e molho Caesar.',
        'imagem': 'https://upload.wikimedia.org/wikipedia/commons/thumb/c/cf/Salad_Caesar_with_chicken_breast.jpg/800px-Salad_Caesar_with_chicken_breast.jpg',
        'categoria': 'Lanches',
        'ingredientes_padrao': ['Alface', 'Croutons', 'Queijo Parmesão'],
        'ingredientes_opcionais': {'Frango Grelhado': 7.00, 'Bacon Crocante': 5.00}
    },
    '4': {
        'nome': 'Coca-Cola Lata',
        'preco_base': 5.00,
        'descricao': 'Lata 350ml.',
        'imagem': 'https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Coca-Cola_Can_July_2019.jpg/800px-Coca-Cola_Can_July_2019.jpg',
        'categoria': 'Bebidas'
    },
    '5': {
        'nome': 'Água Mineral 500ml',
        'preco_base': 3.00,
        'descricao': 'Garrafa de 500ml.',
        'imagem': 'https://upload.wikimedia.org/wikipedia/commons/thumb/9/96/Fiji-Water-500ml.jpg/800px-Fiji-Water-500ml.jpg',
        'categoria': 'Bebidas'
    },
    '6': {
        'nome': 'Ketchup Sachê',
        'preco_base': 1.00,
        'descricao': 'Sachê de 8g.',
        'imagem': 'https://upload.wikimedia.org/wikipedia/commons/thumb/0/02/Ketchup-packet-3.jpg/800px-Ketchup-packet-3.jpg',
        'categoria': 'Molhos'
    },
    '7': {
        'nome': 'Maionese Sachê',
        'preco_base': 1.00,
        'descricao': 'Sachê de 8g.',
        'imagem': 'https://upload.wikimedia.org/wikipedia/commons/thumb/6/6f/Mayonnaise_sachet.jpg/800px-Maionese_sachet.jpg',
        'categoria': 'Molhos'
    },
    '8': {
        'nome': 'Chocolate Snickers',
        'preco_base': 4.50,
        'descricao': 'Barra de chocolate com caramelo e amendoim.',
        'imagem': 'https://upload.wikimedia.org/wikipedia/commons/thumb/a/ac/Snickers-Wrapper.JPG/800px-Snickers-Wrapper.JPG',
        'categoria': 'Bomboniere'
    },
    '9': {
        'nome': 'Bala Halls',
        'preco_base': 2.00,
        'descricao': 'Bala refrescante sabor cereja.',
        'imagem': 'https://upload.wikimedia.org/wikipedia/commons/thumb/c/c9/Halls_packet.png/800px-Halls_packet.png',
        'categoria': 'Bomboniere'
    }
}

@app.route('/')
def index():
    return redirect(url_for('mostrar_cardapio'))

@app.route('/cardapio')
def mostrar_cardapio():
    return render_template('cardapio.html', cardapio=cardapio)

@app.route('/adicionar_ao_carrinho', methods=['POST'])
def adicionar_ao_carrinho():
    item_id = request.form.get('item_id')
    ingredientes_selecionados = request.form.getlist('ingredientes')
    
    if 'carrinho' not in session:
        session['carrinho'] = {}
    
    item = cardapio.get(item_id)
    if item:
        item_hash = str(uuid.uuid4())
        
        # Se o item não tem ingredientes opcionais, o preço é o base
        preco_total = item.get('preco_base', 0)
        ingredientes_finais = []
        
        # Processa ingredientes padrao (se existirem)
        if 'ingredientes_padrao' in item:
            for ingrediente_padrao in item['ingredientes_padrao']:
                if ingrediente_padrao in ingredientes_selecionados:
                    ingredientes_finais.append(ingrediente_padrao)
        
        # Processa ingredientes opcionais (se existirem)
        if 'ingredientes_opcionais' in item:
            for ingrediente_opcional in item['ingredientes_opcionais']:
                if ingrediente_opcional in ingredientes_selecionados:
                    preco_total += item['ingredientes_opcionais'][ingrediente_opcional]
                    ingredientes_finais.append(ingrediente_opcional)

        session['carrinho'][item_hash] = {
            'id_produto': item_id,
            'nome': item['nome'],
            'preco': preco_total,
            'quantidade': 1,
            'ingredientes': ingredientes_finais
        }
    
    return redirect(url_for('mostrar_carrinho'))

@app.route('/carrinho')
def mostrar_carrinho():
    carrinho = session.get('carrinho', {})
    total = sum(item['preco'] * item['quantidade'] for item in carrinho.values())
    return render_template('carrinho.html', carrinho=carrinho, total=total)

@app.route('/remover_do_carrinho/<item_hash>')
def remover_do_carrinho(item_hash):
    if 'carrinho' in session and item_hash in session['carrinho']:
        del session['carrinho'][item_hash]
    return redirect(url_for('mostrar_carrinho'))

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        metodo_pagamento = request.form.get('metodo_pagamento')
        carrinho = session.get('carrinho', {})
        total = sum(item['preco'] * item['quantidade'] for item in carrinho.values())
        
        print(f"Novo pedido recebido:")
        print(f"Método de pagamento: {metodo_pagamento}")
        print("Itens:")
        for item in carrinho.values():
            ingredientes_str = ', '.join(item.get('ingredientes', []))
            print(f"- {item['quantidade']}x {item['nome']} ({ingredientes_str}) - R${item['preco']:.2f}")
        print(f"Total: R${total:.2f}")

        session.pop('carrinho', None)
        
        return redirect(url_for('confirmacao'))
    
    carrinho = session.get('carrinho', {})
    total = sum(item['preco'] * item['quantidade'] for item in carrinho.values())
    
    if not carrinho:
        return redirect(url_for('mostrar_cardapio'))
        
    return render_template('checkout.html', carrinho=carrinho, total=total)

@app.route('/confirmacao')
def confirmacao():
    return render_template('confirmacao.html')

if __name__ == '__main__':
    app.run(debug=True)

    #integrando git#
   echo "# loja" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/thquest/loja.git
git push -u origin main