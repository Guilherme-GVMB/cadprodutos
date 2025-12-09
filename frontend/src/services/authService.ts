import api from './api'

export interface LoginData {
  username: string
  password: string
}

export interface TokenResponse {
  access_token: string
  token_type: string
  expires_in: number
}

export const authService = {
  async login(data: LoginData): Promise<TokenResponse> {
    const response = await api.post<TokenResponse>('/api/v1/auth/login', data)
    return response.data
  },

  async refresh(): Promise<TokenResponse> {
    const response = await api.post<TokenResponse>('/api/v1/auth/refresh')
    return response.data
  },
}

