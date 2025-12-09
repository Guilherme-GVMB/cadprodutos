import { useState, useEffect } from 'react'
import { useNavigate, useParams } from 'react-router-dom'
import { produtoService, ProdutoCreate } from '../services/produtoService'
import Layout from '../components/Layout'
import toast from 'react-hot-toast'

export default function ProdutoForm() {
  const { id } = useParams()
  const navigate = useNavigate()
  const isEdit = !!id

  const [loading, setLoading] = useState(false)
  const [uploading, setUploading] = useState(false)
  const [formData, setFormData] = useState<ProdutoCreate>({
    nome: '',
    filial: '',
    origem_produto: '',
    descricao_tecnica: '',
    descricao_auxiliar: '',
    finalidade: '',
    tipo_material: '',
    classe: '',
    subclasses: '',
    unidade_medida: '',
    demanda_mensal: 0,
    imagem_url: '',
    status: true,
  })
  const [previewImage, setPreviewImage] = useState<string>('')

  useEffect(() => {
    if (isEdit && id) {
      loadProduto()
    }
  }, [id, isEdit])

  const loadProduto = async () => {
    try {
      setLoading(true)
      const produto = await produtoService.getById(Number(id))
      setFormData({
        nome: produto.nome,
        filial: produto.filial || '',
        origem_produto: produto.origem_produto || '',
        descricao_tecnica: produto.descricao_tecnica || '',
        descricao_auxiliar: produto.descricao_auxiliar || '',
        finalidade: produto.finalidade || '',
        tipo_material: produto.tipo_material || '',
        classe: produto.classe || '',
        subclasses: produto.subclasses || '',
        unidade_medida: produto.unidade_medida || '',
        demanda_mensal: produto.demanda_mensal,
        imagem_url: produto.imagem_url || '',
        status: produto.status,
      })
      if (produto.imagem_url) {
        setPreviewImage(produto.imagem_url.startsWith('http') ? produto.imagem_url : `http://localhost:8000${produto.imagem_url}`)
      }
    } catch (error: any) {
      toast.error('Erro ao carregar produto')
      navigate('/produtos')
    } finally {
      setLoading(false)
    }
  }

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => {
    const { name, value, type } = e.target
    setFormData((prev) => ({
      ...prev,
      [name]:
        type === 'number'
          ? Number(value)
          : type === 'checkbox'
          ? (e.target as HTMLInputElement).checked
          : value,
    }))
  }

  const handleImageUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (!file) return

    try {
      setUploading(true)
      const response = await produtoService.uploadImage(file)
      setFormData((prev) => ({ ...prev, imagem_url: response.imagem_url }))
      setPreviewImage(`http://localhost:8000${response.imagem_url}`)
      toast.success('Imagem enviada com sucesso!')
    } catch (error: any) {
      toast.error('Erro ao enviar imagem')
    } finally {
      setUploading(false)
    }
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)

    try {
      if (isEdit && id) {
        await produtoService.update(Number(id), formData)
        toast.success('Produto atualizado com sucesso!')
      } else {
        await produtoService.create(formData)
        toast.success('Produto criado com sucesso!')
      }
      navigate('/produtos')
    } catch (error: any) {
      toast.error(error.response?.data?.detail || 'Erro ao salvar produto')
    } finally {
      setLoading(false)
    }
  }

  if (loading && isEdit) {
    return (
      <Layout>
        <div className="p-6 text-center">Carregando...</div>
      </Layout>
    )
  }

  return (
    <Layout>
      <div className="p-6">
        <h1 className="text-3xl font-bold text-gray-900 mb-6">
          {isEdit ? 'Editar Produto' : 'Novo Produto'}
        </h1>

        <form onSubmit={handleSubmit} className="bg-white p-6 rounded-lg shadow-md">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="md:col-span-2">
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Nome <span className="text-red-500">*</span>
              </label>
              <input
                type="text"
                name="nome"
                required
                className="w-full px-3 py-2 border border-gray-300 rounded-md"
                value={formData.nome}
                onChange={handleChange}
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Filial</label>
              <input
                type="text"
                name="filial"
                className="w-full px-3 py-2 border border-gray-300 rounded-md"
                value={formData.filial}
                onChange={handleChange}
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Origem do Produto</label>
              <input
                type="text"
                name="origem_produto"
                className="w-full px-3 py-2 border border-gray-300 rounded-md"
                value={formData.origem_produto}
                onChange={handleChange}
              />
            </div>

            <div className="md:col-span-2">
              <label className="block text-sm font-medium text-gray-700 mb-1">Descrição Técnica</label>
              <textarea
                name="descricao_tecnica"
                rows={3}
                className="w-full px-3 py-2 border border-gray-300 rounded-md"
                value={formData.descricao_tecnica}
                onChange={handleChange}
              />
            </div>

            <div className="md:col-span-2">
              <label className="block text-sm font-medium text-gray-700 mb-1">Descrição Auxiliar</label>
              <textarea
                name="descricao_auxiliar"
                rows={3}
                className="w-full px-3 py-2 border border-gray-300 rounded-md"
                value={formData.descricao_auxiliar}
                onChange={handleChange}
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Finalidade</label>
              <input
                type="text"
                name="finalidade"
                className="w-full px-3 py-2 border border-gray-300 rounded-md"
                value={formData.finalidade}
                onChange={handleChange}
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Tipo de Material</label>
              <input
                type="text"
                name="tipo_material"
                className="w-full px-3 py-2 border border-gray-300 rounded-md"
                value={formData.tipo_material}
                onChange={handleChange}
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Classe</label>
              <input
                type="text"
                name="classe"
                className="w-full px-3 py-2 border border-gray-300 rounded-md"
                value={formData.classe}
                onChange={handleChange}
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Subclasses</label>
              <input
                type="text"
                name="subclasses"
                className="w-full px-3 py-2 border border-gray-300 rounded-md"
                value={formData.subclasses}
                onChange={handleChange}
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Unidade de Medida</label>
              <input
                type="text"
                name="unidade_medida"
                className="w-full px-3 py-2 border border-gray-300 rounded-md"
                value={formData.unidade_medida}
                onChange={handleChange}
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Demanda Mensal</label>
              <input
                type="number"
                name="demanda_mensal"
                min="0"
                className="w-full px-3 py-2 border border-gray-300 rounded-md"
                value={formData.demanda_mensal}
                onChange={handleChange}
              />
            </div>

            <div className="md:col-span-2">
              <label className="block text-sm font-medium text-gray-700 mb-1">Imagem</label>
              <input
                type="file"
                accept="image/*"
                onChange={handleImageUpload}
                disabled={uploading}
                className="w-full px-3 py-2 border border-gray-300 rounded-md"
              />
              {uploading && <p className="text-sm text-gray-500 mt-1">Enviando...</p>}
              {previewImage && (
                <div className="mt-4">
                  <img
                    src={previewImage}
                    alt="Preview"
                    className="max-w-xs h-auto rounded-md"
                  />
                </div>
              )}
            </div>

            <div>
              <label className="flex items-center">
                <input
                  type="checkbox"
                  name="status"
                  checked={formData.status}
                  onChange={(e) =>
                    setFormData((prev) => ({ ...prev, status: e.target.checked }))
                  }
                  className="mr-2"
                />
                <span className="text-sm font-medium text-gray-700">Ativo</span>
              </label>
            </div>
          </div>

          <div className="mt-6 flex gap-4">
            <button
              type="submit"
              disabled={loading}
              className="bg-indigo-600 text-white px-6 py-2 rounded-md hover:bg-indigo-700 disabled:opacity-50"
            >
              {loading ? 'Salvando...' : 'Salvar'}
            </button>
            <button
              type="button"
              onClick={() => navigate('/produtos')}
              className="bg-gray-300 text-gray-700 px-6 py-2 rounded-md hover:bg-gray-400"
            >
              Cancelar
            </button>
          </div>
        </form>
      </div>
    </Layout>
  )
}

