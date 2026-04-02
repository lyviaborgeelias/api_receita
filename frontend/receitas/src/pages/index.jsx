import { useEffect, useState } from 'react'
import api from '../services/api'
import './style.css'

function Home() {
    const [receitas, setReceitas] = useState([]);
    const [form, setForm] = useState({
        nome: "",
        descricao: "",
        categoria: "",
        modo_preparo: "",
    });
    const [ingredientes, setIngredientes] = useState([
        { nome: "", quantidade: "", unidade: "" },
    ]);

    async function getReceitas() {
        const response = await api.get("/receitas");
        setReceitas(response.data);
    }

    useEffect(() => {
        getReceitas();
    }, []);

    async function createReceita(e) {
        e.preventDefault();
        
        const payload = {
            nome: form.nome,
            descricao: form.descricao,
            categoria: form.categoria,
            ingredientes: ingredientes.map(i => ({
                nome: i.nome,
                quantidade: Number(i.quantidade),
                unidade: i.unidade
            })),
            modo_preparo: form.modo_preparo.split('\n').filter(line => line.trim() !== ""),
        };

        await api.post("/receitas", payload);
        setForm({ nome: "", descricao: "", categoria: "", modo_preparo: "" });
        setIngredientes([{ nome: "", quantidade: "", unidade: "" }]);
        getReceitas();
    }

    async function deleteReceita(id) {
        await api.delete(`/receitas/${id}`);
        getReceitas();
    }

    function handleChange(e) {
        setForm({ ...form, [e.target.name]: e.target.value });
    }

    function handleIngredienteChange(index, field, value) {
        const novos = [...ingredientes];
        novos[index][field] = value;
        setIngredientes(novos);
    }

    function addIngrediente() {
        setIngredientes([...ingredientes, { nome: "", quantidade: "", unidade: "" }]);
    }

    return (
        <div className="container">
            <h1>Receitas Gourmet</h1>

            <form onSubmit={createReceita} className="form">
                <input name="nome" placeholder="Nome" value={form.nome} onChange={handleChange} required />
                <input name="descricao" placeholder="Descrição" value={form.descricao} onChange={handleChange} required />
                <input name="categoria" placeholder="Categoria" value={form.categoria} onChange={handleChange} required />

                <textarea
                    name="modo_preparo"
                    placeholder="Modo de preparo (um por linha)"
                    value={form.modo_preparo}
                    onChange={handleChange}
                    required
                />

                <h3>Ingredientes</h3>
                {ingredientes.map((ing, index) => (
                    <div key={index} className="ingrediente">
                        <input
                            placeholder="Ingrediente"
                            value={ing.nome}
                            onChange={(e) => handleIngredienteChange(index, "nome", e.target.value)}
                            required
                        />
                        <input
                            type="number"
                            placeholder="Qtd"
                            value={ing.quantidade}
                            onChange={(e) => handleIngredienteChange(index, "quantidade", e.target.value)}
                            required
                        />
                        <input
                            placeholder="Unidade"
                            value={ing.unidade}
                            onChange={(e) => handleIngredienteChange(index, "unidade", e.target.value)}
                            required
                        />
                    </div>
                ))}

                <button type="button" onClick={addIngrediente}>Adicionar ingrediente</button>
                <button type="submit">Cadastrar Receita</button>
            </form>

            <div className="lista">
                {receitas.map((receita) => (
                    <div key={receita.id} className="card">
                        <h2>{receita.nome}</h2>
                        <p>{receita.descricao}</p>
                        <p><strong>Categoria:</strong> {receita.categoria}</p>

                        <h4>Ingredientes:</h4>
                        <ul>
                            {receita.ingredientes?.map((ing, i) => (
                                <li key={i}>
                                    {ing.nome} - {ing.quantidade} {ing.unidade}
                                </li>
                            ))}
                        </ul>

                        <h4>Modo de preparo:</h4>
                        <ol>
                            {receita.modo_preparo?.map((passo, i) => (
                                <li key={i}>{passo}</li>
                            ))}
                        </ol>

                        <button onClick={() => deleteReceita(receita.id)}>Apagar</button>
                    </div>
                ))}
            </div>
        </div>
    );
}

export default Home;