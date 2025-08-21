import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { PessoaService } from '../services/pessoa';
import { Pessoa, PesoIdeal, PaginationInfo } from '../models/pessoa.model';

@Component({
  selector: 'app-pessoas',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './pessoas.html',
  styleUrl: './pessoas.css'
})
export class Pessoas implements OnInit {
  
  // Dados do formulário
  pessoaAtual: Pessoa = this.novaPessoa();
  pessoaSelecionada: Pessoa | null = null;
  pessoas: Pessoa[] = [];
  
  // Estados da interface
  loading = false;
  mensagem = '';
  erro = false;
  
  // Pesquisa
  searchId: number | null = null;
  searchCpf = '';
  
  // Paginação
  paginacao: PaginationInfo = {
    current_page: 1,
    page_size: 5,
    total_items: 0,
    total_pages: 0,
    has_previous: false,
    has_next: false
  };
  
  // Modal de peso ideal
  pesoIdealModal = false;
  pesoIdealData: PesoIdeal | null = null;
  
  // Data máxima para validação
  dataMaxima: string;

  constructor(private pessoaService: PessoaService) {
    // Data máxima é hoje
    this.dataMaxima = new Date().toISOString().split('T')[0];
  }

  ngOnInit(): void {
    this.listarTodasPessoas();
  }

  // Criar nova pessoa vazia
  novaPessoa(): Pessoa {
    return {
      nome: '',
      data_nasc: '',
      cpf: '',
      sexo: 'M',
      altura: 0,
      peso: 0
    };
  }

  // Limpar formulário
  limparFormulario(): void {
    this.pessoaAtual = this.novaPessoa();
    this.pessoaSelecionada = null;
    this.limparMensagem();
  }

  // Limpar mensagem
  limparMensagem(): void {
    this.mensagem = '';
    this.erro = false;
  }

  // Mostrar mensagem
  mostrarMensagem(msg: string, isErro = false): void {
    this.mensagem = msg;
    this.erro = isErro;
    setTimeout(() => this.limparMensagem(), 5000);
  }

  // Incluir nova pessoa
  incluir(): void {
    if (!this.validarFormulario()) {
      return;
    }

    this.loading = true;
    this.pessoaService.incluirPessoa(this.pessoaAtual).subscribe({
      next: (response) => {
        this.loading = false;
        if (response.success) {
          this.mostrarMensagem('Pessoa incluída com sucesso!');
          this.limparFormulario();
          this.listarTodasPessoas();
        } else {
          this.mostrarMensagem(response.message || 'Erro ao incluir pessoa', true);
        }
      },
      error: (error) => {
        this.loading = false;
        this.mostrarMensagem('Erro ao incluir pessoa: ' + error.message, true);
      }
    });
  }

  // Alterar pessoa existente
  alterar(): void {
    if (!this.pessoaSelecionada || !this.validarFormulario()) {
      return;
    }

    this.loading = true;
    this.pessoaService.alterarPessoa(this.pessoaSelecionada.id!, this.pessoaAtual).subscribe({
      next: (response) => {
        this.loading = false;
        if (response.success) {
          this.mostrarMensagem('Pessoa alterada com sucesso!');
          this.limparFormulario();
          this.listarTodasPessoas();
        } else {
          this.mostrarMensagem(response.message || 'Erro ao alterar pessoa', true);
        }
      },
      error: (error) => {
        this.loading = false;
        this.mostrarMensagem('Erro ao alterar pessoa: ' + error.message, true);
      }
    });
  }

  // Excluir pessoa (compatibilidade - usa pessoaSelecionada)
  excluir(): void {
    if (this.pessoaSelecionada) {
      this.excluirPessoa(this.pessoaSelecionada);
    }
  }

  // Pesquisar (método genérico)
  pesquisar(): void {
    this.listarTodasPessoas();
  }

  // Pesquisar por ID
  pesquisarPorId(): void {
    if (!this.searchId) {
      return;
    }

    this.loading = true;
    this.pessoaService.pesquisarPessoa(this.searchId).subscribe({
      next: (response) => {
        this.loading = false;
        if (response.success) {
          this.pessoas = [response.data];
          this.mostrarMensagem('Pessoa encontrada!');
        } else {
          this.pessoas = [];
          this.mostrarMensagem('Pessoa não encontrada', true);
        }
      },
      error: (error) => {
        this.loading = false;
        this.pessoas = [];
        this.mostrarMensagem('Erro ao pesquisar pessoa: ' + error.message, true);
      }
    });
  }

  // Pesquisar por CPF
  pesquisarPorCpf(): void {
    if (!this.searchCpf) {
      return;
    }

    this.loading = true;
    this.pessoaService.pesquisarPorCpf(this.searchCpf).subscribe({
      next: (response) => {
        this.loading = false;
        if (response.success) {
          this.pessoas = [response.data];
          this.mostrarMensagem('Pessoa encontrada!');
        } else {
          this.pessoas = [];
          this.mostrarMensagem('Pessoa não encontrada', true);
        }
      },
      error: (error) => {
        this.loading = false;
        this.pessoas = [];
        this.mostrarMensagem('Erro ao pesquisar pessoa: ' + error.message, true);
      }
    });
  }

  // Listar todas as pessoas
  listarTodasPessoas(): void {
    this.carregarPagina(1);
  }

  // Carregar página específica
  carregarPagina(page: number): void {
    this.loading = true;
    this.pessoaService.listarPessoasPaginado(page, this.paginacao.page_size).subscribe({
      next: (response) => {
        this.loading = false;
        if (response.success) {
          this.pessoas = response.data;
          this.paginacao = response.pagination;
          this.mostrarMensagem(`${this.pessoas.length} pessoa(s) encontrada(s) (página ${this.paginacao.current_page} de ${this.paginacao.total_pages})`);
        } else {
          this.mostrarMensagem('Erro ao listar pessoas', true);
        }
      },
      error: (error) => {
        this.loading = false;
        this.mostrarMensagem('Erro ao listar pessoas: ' + error.message, true);
      }
    });
  }

  // Navegar para página anterior
  paginaAnterior(): void {
    if (this.paginacao.has_previous) {
      this.carregarPagina(this.paginacao.current_page - 1);
    }
  }

  // Navegar para próxima página
  proximaPagina(): void {
    if (this.paginacao.has_next) {
      this.carregarPagina(this.paginacao.current_page + 1);
    }
  }

  // Navegar para página específica
  irParaPagina(page: number): void {
    if (page >= 1 && page <= this.paginacao.total_pages) {
      this.carregarPagina(page);
    }
  }

  // Alterar tamanho da página
  alterarTamanhoPagina(pageSize: number): void {
    this.paginacao.page_size = pageSize;
    this.carregarPagina(1);
  }

  // Obter array de páginas para exibição
  getPaginasExibicao(): number[] {
    const totalPages = this.paginacao.total_pages;
    const currentPage = this.paginacao.current_page;
    const pagesToShow = 5;
    
    let startPage = Math.max(1, currentPage - Math.floor(pagesToShow / 2));
    let endPage = Math.min(totalPages, startPage + pagesToShow - 1);
    
    if (endPage - startPage < pagesToShow - 1) {
      startPage = Math.max(1, endPage - pagesToShow + 1);
    }
    
    const pages = [];
    for (let i = startPage; i <= endPage; i++) {
      pages.push(i);
    }
    
    return pages;
  }

  // Selecionar pessoa da lista
  selecionarPessoa(pessoa: Pessoa): void {
    this.pessoaSelecionada = pessoa;
    this.pessoaAtual = { ...pessoa };
    this.mostrarMensagem(`Pessoa ${pessoa.nome} selecionada`);
  }

  // Calcular peso ideal (compatibilidade - usa pessoaSelecionada)
  calcularPesoIdeal(): void {
    if (this.pessoaSelecionada) {
      this.calcularPesoIdealDireto(this.pessoaSelecionada);
    }
  }

  // Fechar modal
  fecharModal(): void {
    this.pesoIdealModal = false;
    this.pesoIdealData = null;
  }

  // Validar formulário
  validarFormulario(): boolean {
    if (!this.pessoaAtual.nome || !this.pessoaAtual.cpf || !this.pessoaAtual.data_nasc || 
        !this.pessoaAtual.sexo || !this.pessoaAtual.altura || !this.pessoaAtual.peso) {
      this.mostrarMensagem('Todos os campos são obrigatórios', true);
      return false;
    }

    // Validar CPF
    const cpfRegex = /^\d{3}\.\d{3}\.\d{3}-\d{2}$/;
    if (!cpfRegex.test(this.pessoaAtual.cpf)) {
      this.mostrarMensagem('CPF deve estar no formato XXX.XXX.XXX-XX', true);
      return false;
    }

    // Validar data
    const hoje = new Date();
    const dataNasc = new Date(this.pessoaAtual.data_nasc);
    if (dataNasc > hoje) {
      this.mostrarMensagem('Data de nascimento não pode ser futura', true);
      return false;
    }

    // Validar altura (convertida automaticamente para metros)
    const altura = typeof this.pessoaAtual.altura === 'string' ? parseFloat(this.pessoaAtual.altura) : this.pessoaAtual.altura;
    if (altura < 0.1 || altura > 3.0) {
      this.mostrarMensagem('Altura deve estar entre 0.1 e 3.0 metros', true);
      return false;
    }

    // Validar peso (convertido automaticamente para kg)
    const peso = typeof this.pessoaAtual.peso === 'string' ? parseFloat(this.pessoaAtual.peso) : this.pessoaAtual.peso;
    if (peso < 0.1 || peso > 500) {
      this.mostrarMensagem('Peso deve estar entre 0.1 e 500 kg', true);
      return false;
    }

    return true;
  }

  // Método chamado pelo formulário
  onSubmit(): void {
    if (this.pessoaSelecionada) {
      this.alterar();
    } else {
      this.incluir();
    }
  }

  // Formatar CPF automaticamente
  formatarCPF(event: any): void {
    let valor = event.target.value;
    
    // Remove tudo que não é dígito
    valor = valor.replace(/\D/g, '');
    
    // Aplica a máscara
    if (valor.length >= 11) {
      valor = valor.replace(/(\d{3})(\d{3})(\d{3})(\d{2})/, '$1.$2.$3-$4');
    } else if (valor.length >= 9) {
      valor = valor.replace(/(\d{3})(\d{3})(\d{3})/, '$1.$2.$3');
    } else if (valor.length >= 6) {
      valor = valor.replace(/(\d{3})(\d{3})/, '$1.$2');
    } else if (valor.length >= 3) {
      valor = valor.replace(/(\d{3})/, '$1');
    }
    
    // Atualiza o modelo e o campo
    this.pessoaAtual.cpf = valor;
    event.target.value = valor;
  }

  // Permitir apenas números, backspace, delete, tab, setas
  permitirApenasNumerosCPF(event: KeyboardEvent): boolean {
    const tecla = event.key;
    
    // Teclas permitidas: números, backspace, delete, tab, setas
    if (tecla === 'Backspace' || tecla === 'Delete' || tecla === 'Tab' || 
        tecla === 'ArrowLeft' || tecla === 'ArrowRight' || 
        tecla === 'ArrowUp' || tecla === 'ArrowDown') {
      return true;
    }
    
    // Permite apenas dígitos
    if (!/^\d$/.test(tecla)) {
      event.preventDefault();
      return false;
    }
    
    return true;
  }

  // Formatar CPF na pesquisa
  formatarCPFPesquisa(event: any): void {
    let valor = event.target.value;
    
    // Remove tudo que não é dígito
    valor = valor.replace(/\D/g, '');
    
    // Aplica a máscara
    if (valor.length >= 11) {
      valor = valor.replace(/(\d{3})(\d{3})(\d{3})(\d{2})/, '$1.$2.$3-$4');
    } else if (valor.length >= 9) {
      valor = valor.replace(/(\d{3})(\d{3})(\d{3})/, '$1.$2.$3');
    } else if (valor.length >= 6) {
      valor = valor.replace(/(\d{3})(\d{3})/, '$1.$2');
    } else if (valor.length >= 3) {
      valor = valor.replace(/(\d{3})/, '$1');
    }
    
    // Atualiza o modelo
    this.searchCpf = valor;
    event.target.value = valor;
  }

  // Selecionar pessoa para edição
  selecionarParaEdicao(pessoa: Pessoa): void {
    this.pessoaSelecionada = pessoa;
    this.pessoaAtual = { ...pessoa };
    this.mostrarMensagem(`Editando ${pessoa.nome}`);
    
    // Atualizar campos formatados na interface
    setTimeout(() => {
      // Formatar altura para exibição (metros para cm)
      const alturaInput = document.getElementById('altura') as HTMLInputElement;
      if (alturaInput && pessoa.altura) {
        const alturaEmCm = Math.round(pessoa.altura * 100);
        alturaInput.value = `${alturaEmCm}`;
      }
      
      // Formatar peso para exibição (kg para formato sem decimal)
      const pesoInput = document.getElementById('peso') as HTMLInputElement;
      if (pesoInput && pessoa.peso) {
        const pesoFormatado = Math.round(pessoa.peso * 10);
        pesoInput.value = `${pesoFormatado}`;
      }
    }, 10);
    
    // Scroll para o formulário
    setTimeout(() => {
      const formElement = document.querySelector('.form-section');
      if (formElement) {
        formElement.scrollIntoView({ behavior: 'smooth' });
      }
    }, 100);
  }

  // Excluir pessoa diretamente da tabela
  excluirPessoa(pessoa: Pessoa): void {
    if (!confirm(`Tem certeza que deseja excluir ${pessoa.nome}?`)) {
      return;
    }

    this.loading = true;
    this.pessoaService.excluirPessoa(pessoa.id!).subscribe({
      next: (response) => {
        this.loading = false;
        if (response.success) {
          this.mostrarMensagem('Pessoa excluída com sucesso!');
          this.limparFormulario();
          this.listarTodasPessoas();
        } else {
          this.mostrarMensagem(response.message || 'Erro ao excluir pessoa', true);
        }
      },
      error: (error) => {
        this.loading = false;
        this.mostrarMensagem('Erro ao excluir pessoa: ' + error.message, true);
      }
    });
  }

  // Calcular peso ideal diretamente da tabela
  calcularPesoIdealDireto(pessoa: Pessoa): void {
    this.loading = true;
    this.pessoaService.calcularPesoIdeal(pessoa.id!).subscribe({
      next: (response) => {
        this.loading = false;
        if (response.success) {
          this.pesoIdealData = response.data;
          this.pesoIdealModal = true;
        } else {
          this.mostrarMensagem('Erro ao calcular peso ideal', true);
        }
      },
      error: (error) => {
        this.loading = false;
        this.mostrarMensagem('Erro ao calcular peso ideal: ' + error.message, true);
      }
    });
  }

  // Cancelar edição
  cancelarEdicao(): void {
    this.limparFormulario();
    this.mostrarMensagem('Edição cancelada');
  }

  // Limpar pesquisa
  limparPesquisa(): void {
    this.searchId = null;
    this.searchCpf = '';
    this.listarTodasPessoas();
    this.mostrarMensagem('Filtros removidos');
  }

  // Formatar altura automaticamente (cm para metros)
  formatarAltura(event: any): void {
    let valor = event.target.value.replace(/\D/g, ''); // Remove tudo que não é dígito
    
    if (valor.length === 0) {
      this.pessoaAtual.altura = 0;
      event.target.value = '';
      return;
    }
    
    // Converte para metros (175 cm = 1.75 m)
    let alturaEmMetros = parseInt(valor) / 100;
    
    // Limita entre 0.1 e 3.0 metros
    if (alturaEmMetros < 0.1) alturaEmMetros = 0.1;
    if (alturaEmMetros > 3.0) alturaEmMetros = 3.0;
    
    // Atualiza o modelo
    this.pessoaAtual.altura = parseFloat(alturaEmMetros.toFixed(2));
    
    // Formata para exibição
    const alturaEmCm = Math.round(alturaEmMetros * 100);
    event.target.value = `${alturaEmCm}`;
  }

  // Permitir apenas números para altura
  permitirApenasNumerosAltura(event: KeyboardEvent): boolean {
    const tecla = event.key;
    
    // Teclas permitidas: números, backspace, delete, tab, setas
    if (tecla === 'Backspace' || tecla === 'Delete' || tecla === 'Tab' || 
        tecla === 'ArrowLeft' || tecla === 'ArrowRight' || 
        tecla === 'ArrowUp' || tecla === 'ArrowDown') {
      return true;
    }
    
    // Permite apenas dígitos
    if (!/^[0-9]$/.test(tecla)) {
      event.preventDefault();
      return false;
    }
    
    return true;
  }

  // Formatar peso automaticamente
  formatarPeso(event: any): void {
    let valor = event.target.value.replace(/\D/g, ''); // Remove tudo que não é dígito
    
    if (valor.length === 0) {
      this.pessoaAtual.peso = 0;
      event.target.value = '';
      return;
    }
    
    // Converte para kg com 1 casa decimal (705 = 70.5 kg)
    let pesoEmKg = parseInt(valor) / 10;
    
    // Limita entre 0.1 e 500 kg
    if (pesoEmKg < 0.1) pesoEmKg = 0.1;
    if (pesoEmKg > 500.0) pesoEmKg = 500.0;
    
    // Atualiza o modelo
    this.pessoaAtual.peso = parseFloat(pesoEmKg.toFixed(1));
    
    // Formata para exibição
    const pesoFormatado = Math.round(pesoEmKg * 10);
    event.target.value = `${pesoFormatado}`;
  }

  // Permitir apenas números para peso
  permitirApenasNumerosPeso(event: KeyboardEvent): boolean {
    const tecla = event.key;
    
    // Teclas permitidas: números, backspace, delete, tab, setas
    if (tecla === 'Backspace' || tecla === 'Delete' || tecla === 'Tab' || 
        tecla === 'ArrowLeft' || tecla === 'ArrowRight' || 
        tecla === 'ArrowUp' || tecla === 'ArrowDown') {
      return true;
    }
    
    // Permite apenas dígitos
    if (!/^[0-9]$/.test(tecla)) {
      event.preventDefault();
      return false;
    }
    
    return true;
  }

}
