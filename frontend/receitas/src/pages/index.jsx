import { useEffect, useState, useRef } from 'react'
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
        console.log(response.data);
        setReceitas(response.data);
    }


    useEffect(() => {
        getReceitas();
    }, []);

    async function createReceita(e) {
        e.preventDefault();

        await api.post("/receitas", {
            nome: form.nome,
            descricao: form.descricao,
            categoria: form.categoria,
            ingredientes: ingredientes.map(i => ({
                nome: i.nome,
                quantidade: Number(i.quantidade),
                unidade: i.unidade
            })),
            modo_preparo: [form.modo_preparo],
        });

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

    function removeIngrediente(index) {
        const novos = ingredientes.filter((_, i) => i !== index);
        setIngredientes(novos);
    }

    return (
        <div className="container">
            <h1>Receitas Gourmet</h1>

            {/* FORM */}
            <form onSubmit={createReceita} className="form">
                <input name="nome" placeholder="Nome" value={form.nome} onChange={handleChange} />
                <input name="descricao" placeholder="Descrição" value={form.descricao} onChange={handleChange} />
                <input name="categoria" placeholder="Categoria" value={form.categoria} onChange={handleChange} />

                <textarea
                    name="modo_preparo"
                    placeholder="Modo de preparo"
                    value={form.modo_preparo}
                    onChange={handleChange}
                />

                <h3>Ingredientes</h3>

                {ingredientes.map((ing, index) => (
                    <div key={index} className="ingrediente">
                        <input
                            placeholder="Nome"
                            value={ing.nome}
                            onChange={(e) => handleIngredienteChange(index, "nome", e.target.value)}
                        />
                        <input
                            placeholder="Qtd"
                            value={ing.quantidade}
                            onChange={(e) => handleIngredienteChange(index, "quantidade", e.target.value)}
                        />
                        <input
                            placeholder="Unidade"
                            value={ing.unidade}
                            onChange={(e) => handleIngredienteChange(index, "unidade", e.target.value)}
                        />
                    </div>
                ))}

                <button type="button" onClick={addIngrediente}>Adicionar ingrediente</button>

                <button type="submit">Cadastrar</button>
            </form>

            {/* LISTA */}
            <div className="lista">
                {receitas.map((receita, index) => (
                    <div key={index} className="card">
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
                        <p>{receita.modo_preparo?.join(", ")}</p>

                        <button onClick={() => deleteReceita(receita.id)}>Apagar</button>
                    </div>
                ))}
            </div>
        </div>
    );
}

export default Home;