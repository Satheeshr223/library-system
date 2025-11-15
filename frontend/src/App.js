import React, {useEffect, useState} from 'react'

const API = 'http://localhost:5000/api'

export default function App(){
  const [books, setBooks] = useState([])
  const [q, setQ] = useState('')
  const [form, setForm] = useState({title:'', author:'', copies:1})

  useEffect(()=>{ fetchBooks() }, [])

  function fetchBooks(){
    const url = q ? `${API}/books?q=${encodeURIComponent(q)}` : `${API}/books`
    fetch(url).then(r=>r.json()).then(setBooks)
  }

  function addBook(e){
    e.preventDefault()
    fetch(`${API}/books`,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(form)})
      .then(r=>r.json()).then(_=>{ setForm({title:'',author:'',copies:1}); fetchBooks() })
  }

  function del(id){
    fetch(`${API}/books/${id}`,{method:'DELETE'}).then(fetchBooks)
  }

  return (
    <div className="container">
      <h1>Library</h1>

      <section className="search">
        <input value={q} onChange={e=>setQ(e.target.value)} placeholder="search title or author" />
        <button onClick={fetchBooks}>Search</button>
      </section>

      <section className="add">
        <h2>Add book</h2>
        <form onSubmit={addBook}>
          <input value={form.title} placeholder="Title" required onChange={e=>setForm({...form,title:e.target.value})} />
          <input value={form.author} placeholder="Author" required onChange={e=>setForm({...form,author:e.target.value})} />
          <input type="number" value={form.copies} min="1" onChange={e=>setForm({...form,copies:parseInt(e.target.value||1)})} />
          <button type="submit">Add</button>
        </form>
      </section>

      <section className="list">
        <h2>Books</h2>
        <table>
          <thead><tr><th>Title</th><th>Author</th><th>Copies</th><th>Action</th></tr></thead>
          <tbody>
            {books.map(b=> (
              <tr key={b.id}>
                <td>{b.title}</td>
                <td>{b.author}</td>
                <td>{b.copies}</td>
                <td><button onClick={()=>del(b.id)}>Delete</button></td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </div>
  )
}
