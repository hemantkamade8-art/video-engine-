//<![CDATA[
    async function startEngine() {
      const url = document.getElementById('videoUrl').value.trim();
      
      // PASTE YOUR RENDER URL ON THE NEXT LINE inside the quotes
      const myEngineURL = "https://your-render-url-goes-here.onrender.com"; 

      if(!url) { alert("Please paste a link!"); return; }

      document.getElementById('inputView').style.display = 'none';
      document.getElementById('loader').style.display = 'block';

      try {
        const response = await fetch(`${myEngineURL}/download?url=${url}`);
        const data = await response.json();

        if (data.url) {
          document.getElementById('loader').style.display = 'none';
          document.getElementById('resultContainer').style.display = 'block';
          
          document.getElementById('resTitle').innerText = data.title;
          document.getElementById('resMeta').innerText = "Duration: " + (data.duration || "N/A");
          
          if(data.thumbnail) {
            const img = document.getElementById('resThumb');
            img.src = data.thumbnail;
            img.style.display = 'block';
            document.getElementById('thumbText').style.display = 'none';
          }

          const dlBtn = document.getElementById('dlLink');
          dlBtn.href = data.url;
        } else {
            throw new Error("Could not extract video link.");
        }
      } catch (e) {
        alert("Extraction Error: Make sure the link is correct and not private.");
        resetView();
      }
    }

    function resetView() {
      document.getElementById('resultContainer').style.display = 'none';
      document.getElementById('loader').style.display = 'none';
      document.getElementById('inputView').style.display = 'block';
      document.getElementById('videoUrl').value = '';
    }
//]]>
