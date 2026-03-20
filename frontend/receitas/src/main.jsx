import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import Home from './pages/' // Isso é um componente React que está sendo importado do arquivo do caminho
// Não precisa do /index.jsx, porque sempre que existe um arquivo index, ele é automaticamente chamado

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <Home />
  </StrictMode>,
)