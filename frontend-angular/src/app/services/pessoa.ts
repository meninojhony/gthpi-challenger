import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Pessoa, ApiResponse, PesoIdeal } from '../models/pessoa.model';

@Injectable({
  providedIn: 'root'
})
export class PessoaService {
  private readonly API_BASE = 'http://localhost:8000/api/pessoas/';
  
  private httpOptions = {
    headers: new HttpHeaders({
      'Content-Type': 'application/json'
    })
  };

  constructor(private http: HttpClient) { }

  // Listar todas as pessoas
  listarPessoas(): Observable<ApiResponse<Pessoa[]>> {
    return this.http.get<ApiResponse<Pessoa[]>>(this.API_BASE, this.httpOptions);
  }

  // Listar pessoas com paginação
  listarPessoasPaginado(page: number = 1, pageSize: number = 5): Observable<any> {
    return this.http.get<any>(`${this.API_BASE}?page=${page}&page_size=${pageSize}`, this.httpOptions);
  }

  // Incluir nova pessoa
  incluirPessoa(pessoa: Pessoa): Observable<ApiResponse<Pessoa>> {
    return this.http.post<ApiResponse<Pessoa>>(
      `${this.API_BASE}incluir/`, 
      pessoa, 
      this.httpOptions
    );
  }

  // Pesquisar pessoa por ID
  pesquisarPessoa(id: number): Observable<ApiResponse<Pessoa>> {
    return this.http.get<ApiResponse<Pessoa>>(
      `${this.API_BASE}${id}/`, 
      this.httpOptions
    );
  }

  // Alterar pessoa
  alterarPessoa(id: number, pessoa: Pessoa): Observable<ApiResponse<Pessoa>> {
    return this.http.put<ApiResponse<Pessoa>>(
      `${this.API_BASE}${id}/alterar/`, 
      pessoa, 
      this.httpOptions
    );
  }

  // Excluir pessoa
  excluirPessoa(id: number): Observable<ApiResponse<any>> {
    return this.http.delete<ApiResponse<any>>(
      `${this.API_BASE}${id}/excluir/`, 
      this.httpOptions
    );
  }

  // Pesquisar por CPF
  pesquisarPorCpf(cpf: string): Observable<ApiResponse<Pessoa>> {
    return this.http.get<ApiResponse<Pessoa>>(
      `${this.API_BASE}cpf/${cpf}/`, 
      this.httpOptions
    );
  }

  // Calcular peso ideal
  calcularPesoIdeal(id: number): Observable<ApiResponse<PesoIdeal>> {
    return this.http.post<ApiResponse<PesoIdeal>>(
      `${this.API_BASE}${id}/peso-ideal/`, 
      {}, 
      this.httpOptions
    );
  }
}
