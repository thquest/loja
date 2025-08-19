document.addEventListener('DOMContentLoaded', function() {
    const painelLateral = document.getElementById('painel-lateral');
    const btnFechar = document.getElementById('btn-fechar-painel');
    const botoesSelecionar = document.querySelectorAll('.btn-selecionar-item');
    const formItem = document.getElementById('form-item');
    
    // Elementos do painel
    const itemNomePainel = document.getElementById('item-nome-painel');
    const itemDescricaoPainel = document.getElementById('item-descricao-painel');
    const itemImagemPainel = document.getElementById('item-imagem-painel');
    const itemIdInput = document.getElementById('item-id-input');
    const precoTotalPainel = document.getElementById('preco-total-painel');
    const ingredientesPadraoContainer = document.querySelector('#ingredientes-padrao-painel .ingredientes-pills-grid');
    const ingredientesOpcionaisContainer = document.querySelector('#ingredientes-opcionais-painel .ingredientes-pills-grid');
    const ingredientesPadraoSecao = document.getElementById('ingredientes-padrao-painel');
    const ingredientesOpcionaisSecao = document.getElementById('ingredientes-opcionais-painel');

    // Elementos da navegação rápida
    const tabsCategorias = document.querySelectorAll('.tab-categoria');
    const secoesCardapio = document.querySelectorAll('.cardapio-secao');
    
    // O cardapioData agora vem diretamente do HTML
    // const cardapioData = ...;

    // Lógica para as abas de navegação rápida
    tabsCategorias.forEach(tab => {
        tab.addEventListener('click', () => {
            const categoria = tab.dataset.categoria;

            tabsCategorias.forEach(t => t.classList.remove('active'));
            tab.classList.add('active');

            secoesCardapio.forEach(secao => {
                if (secao.dataset.categoria === categoria) {
                    secao.classList.add('active');
                } else {
                    secao.classList.remove('active');
                }
            });
        });
    });

    // Lógica para abrir o painel e popular os dados do item
    botoesSelecionar.forEach(button => {
        button.addEventListener('click', function() {
            const itemId = this.dataset.itemId;
            const item = cardapioData[itemId];

            if (!item) {
                console.error('Item não encontrado no cardápio.');
                return;
            }

            // Popula os dados do painel com as informações do item
            itemNomePainel.textContent = item.nome;
            itemDescricaoPainel.textContent = item.descricao || '';
            itemIdInput.value = itemId;

            if (item.imagem) {
                itemImagemPainel.src = item.imagem;
                itemImagemPainel.style.display = 'block';
            } else {
                itemImagemPainel.style.display = 'none';
            }
            
            // Limpa containers de ingredientes
            ingredientesPadraoContainer.innerHTML = '';
            ingredientesOpcionaisContainer.innerHTML = '';
            
            // Esconde as seções de ingredientes por padrão
            ingredientesPadraoSecao.style.display = 'none';
            ingredientesOpcionaisSecao.style.display = 'none';

            // Verifica se o item tem ingredientes para mostrar as seções
            if (item.ingredientes_padrao && item.ingredientes_padrao.length > 0) {
                ingredientesPadraoSecao.style.display = 'block';
                item.ingredientes_padrao.forEach(ingrediente => {
                    const label = document.createElement('label');
                    label.innerHTML = `
                        <input type="checkbox" name="ingredientes" value="${ingrediente}" checked>
                        <span class="ingrediente-pill">${ingrediente}</span>
                    `;
                    ingredientesPadraoContainer.appendChild(label);
                });
            }

            if (item.ingredientes_opcionais && Object.keys(item.ingredientes_opcionais).length > 0) {
                ingredientesOpcionaisSecao.style.display = 'block';
                for (const ingrediente in item.ingredientes_opcionais) {
                    const precoAdicional = item.ingredientes_opcionais[ingrediente];
                    const label = document.createElement('label');
                    label.innerHTML = `
                        <input type="checkbox" name="ingredientes" value="${ingrediente}" data-preco="${precoAdicional}">
                        <span class="ingrediente-pill">${ingrediente} (+R$${precoAdicional.toFixed(2)})</span>
                    `;
                    ingredientesOpcionaisContainer.appendChild(label);
                }
            }

            // Atualiza o preço inicial
            atualizarPreco(item.preco_base);

            // Adiciona listener para recalcular o preço ao selecionar opcionais
            const checkboxes = formItem.querySelectorAll('input[type="checkbox"]');
            checkboxes.forEach(checkbox => {
                checkbox.addEventListener('change', function() {
                    let precoAtual = item.preco_base;
                    ingredientesOpcionaisContainer.querySelectorAll('input[type="checkbox"]:checked').forEach(checkedBox => {
                        precoAtual += parseFloat(checkedBox.dataset.preco);
                    });
                    atualizarPreco(precoAtual);
                });
            });

            painelLateral.classList.add('aberto');
        });
    });

    // Função para fechar o painel lateral
    btnFechar.addEventListener('click', function() {
        painelLateral.classList.remove('aberto');
    });

    // Função para atualizar o texto do preço
    function atualizarPreco(preco) {
        precoTotalPainel.textContent = preco.toFixed(2);
    }
});