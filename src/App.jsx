import { useState, useEffect } from 'react';

function App() {
  const [allNouns, setAllNouns] = useState([]);
  const [currentFilter, setCurrentFilter] = useState('all');
  const [search, setSearch] = useState('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(false);

  useEffect(() => {
    fetch('./nouns.json')
      .then(res => res.json())
      .then(data => {
        setAllNouns(data);
        setLoading(false);
      })
      .catch(err => {
        console.error('Failed to load nouns:', err);
        setError(true);
        setLoading(false);
      });
  }, []);

  const filteredNouns = allNouns.filter(n => {
    const matchesFilter = currentFilter === 'all' || n.category === currentFilter;
    const searchLower = search.toLowerCase();
    const matchesSearch = n.ja.toLowerCase().includes(searchLower) || 
                         n.ch.toLowerCase().includes(searchLower) ||
                         n.category.toLowerCase().includes(searchLower);
    return matchesFilter && matchesSearch;
  });

  return (
    <div className="container">
      <header>
        <h1>Bible Noun Contrast</h1>
        <p className="subtitle">日本語と中国語の聖知名詞対照リスト</p>
      </header>

      <div className="controls">
        <div className="search-box">
          <input 
            type="text" 
            placeholder="検索 (Search)..." 
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            autoComplete="off" 
          />
        </div>
        <div className="filters">
          {['all', '人名', '地名', '植物', 'その他'].map(filter => (
            <button 
              key={filter}
              className={`filter-btn ${currentFilter === filter ? 'active' : ''}`}
              onClick={() => setCurrentFilter(filter)}
            >
              {filter === 'all' ? '全て' : filter}
            </button>
          ))}
        </div>
      </div>

      <div className="noun-grid">
        {loading && <p className="empty-state">読み込み中...</p>}
        {error && !loading && <p className="empty-state">データの読み込みに失敗しました。</p>}
        {!loading && !error && filteredNouns.length === 0 && (
          <p className="empty-state">該当する名詞が見つかりませんでした。</p>
        )}
        {!loading && !error && filteredNouns.map(n => (
          <div className="noun-card" key={n.id}>
            <div className="cat-tag">{n.category}</div>
            <div className="name-pair">
              <div className="name-jp">{n.ja}</div>
              <div className="name-ch">{n.ch}</div>
            </div>
            {n.ref && <div className="ref">{n.ref}</div>}
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;
