import api from './api'

export interface Produto {
  id: number
  nome: string
  filial?: string
  origem_produto?: string
  descricao_tecnica?: string
  descricao_auxiliar?: string
  finalidade?: string
  tipo_material?: string
  classe?: string
  subclasses?: string
  unidade_medida?: string
  demanda_mensal: number
  imagem_url?: string
  status: boolean
  criado_em: string
  atualizado_em?: string
}

export interface ProdutoCreate {
  nome: string
  filial?: string
  origem_produto?: string
  descricao_tecnica?: string
  descricao_auxiliar?: string
  finalidade?: string
  tipo_material?: string
  classe?: string
  subclasses?: string
  unidade_medida?: string
  demanda_mensal?: number
  imagem_url?: string
  status?: boolean
}

export interface ProdutoListResponse {
  items: Produto[]
  total: number
  page: number
  page_size: number
  total_pages: number
}

export interface ProdutoFilters {
  page?: number
  page_size?: number
  nome?: string
  filial?: string
  classe?: string
  status?: boolean
}

export const produtoService = {
  async list(filters: ProdutoFilters = {}): Promise<ProdutoListResponse> {
    const params = new URLSearchParams()
    if (filters.page) params.append('page', filters.page.toString())
    if (filters.page_size) params.append('page_size', filters.page_size.toString())
    if (filters.nome) params.append('nome', filters.nome)
    if (filters.filial) params.append('filial', filters.filial)
    if (filters.classe) params.append('classe', filters.classe)
    if (filters.status !== undefined) params.append('status', filters.status.toString())

    const response = await api.get<ProdutoListResponse>(`/api/v1/produtos?${params.toString()}`)
    return response.data
  },

  async getById(id: number): Promise<Produto> {
    const response = await api.get<Produto>(`/api/v1/produtos/${id}`)
    return response.data
  },

  async create(data: ProdutoCreate): Promise<Produto> {
    const response = await api.post<Produto>('/api/v1/produtos', data)
    return response.data
  },

  async update(id: number, data: Partial<ProdutoCreate>): Promise<Produto> {
    const response = await api.put<Produto>(`/api/v1/produtos/${id}`, data)
    return response.data
  },

  async patch(id: number, data: Partial<ProdutoCreate>): Promise<Produto> {
    const response = await api.patch<Produto>(`/api/v1/produtos/${id}`, data)
    return response.data
  },

  async delete(id: number): Promise<void> {
    await api.delete(`/api/v1/produtos/${id}`)
  },

  async uploadImage(file: File): Promise<{ imagem_url: string }> {
    const formData = new FormData()
    formData.append('file', file)
    const response = await api.post<{ imagem_url: string }>('/api/v1/produtos/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    })
    return response.data
  },
}

