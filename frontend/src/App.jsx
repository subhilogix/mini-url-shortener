
import { useState } from "react";

import Header from "./Components/Header";
import UrlForm from "./Components/UrlForm";
import ResultCard from "./Components/ResultCard";
import UrlHistory from "./Components/UrlHistory";

function App() {
  const [shortenedUrl, setShortenedUrl] = useState(null);
  const [urlHistory, setUrlHistory] = useState([]);

  function handleUrlShortened(data) {
    setShortenedUrl(data);
    setUrlHistory((previousHistory) => [data, ...previousHistory]);
  }

  return (
    <div className="min-h-screen bg-slate-50">
      <Header />

      <UrlForm onUrlShortened={handleUrlShortened} />

      {shortenedUrl && (
        <ResultCard data={shortenedUrl} />
      )}

      <UrlHistory urls={urlHistory} />
    </div>
  );
}

export default App;
