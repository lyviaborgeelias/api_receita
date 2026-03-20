import axios from 'axios'

// Criando conexão com o servidor
const api = axios.create({
    baseURL: 'http://localhost:8000'
})

export default api

// import axios from "axios";

// const api = axios.create({
//   baseURL: "http://127.0.0.1:8000",
// });

// export default api;