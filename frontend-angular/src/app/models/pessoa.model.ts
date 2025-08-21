export interface Pessoa {
  id?: number;
  nome: string;
  data_nasc: string;
  cpf: string;
  sexo: 'M' | 'F';
  altura: number;
  peso: number;
  idade?: number;
  created_at?: string;
  updated_at?: string;
}

export interface ApiResponse<T> {
  success: boolean;
  data: T;
  message: string;
  error?: string;
  pagination?: PaginationInfo;
}

export interface PaginationInfo {
  current_page: number;
  page_size: number;
  total_items: number;
  total_pages: number;
  has_previous: boolean;
  has_next: boolean;
}

export interface PesoIdeal {
  peso_ideal: number;
  pessoa_id: number;
  nome: string;
  sexo: string;
  altura: number;
  peso_atual: number;
  diferenca: number;
}