<script>
  import { onMount, tick } from 'svelte';
  const endpoint=import.meta.env.VITE_CATALOG_URL || 'https://raw.githubusercontent.com/tasteee/models/main/maples/catalog.json';
  const STORE='tasteee.models.preferences.v1';
  const sizes=new Intl.NumberFormat(undefined,{maximumFractionDigits:2});
  const ints=new Intl.NumberFormat();
  const formats=[{label:'Name',value:'name'},{label:'Height',value:'height'},{label:'Triangle count',value:'triangles'}];
  const favorite='favorites', perPage=48;
  let assets=$state([]), q=$state(''), selected=$state(null), order=$state(1), sort=$state('name'), active=$state('all'), page=$state(1), search=$state();
  let lists=$state([]), saved=$state({}), editing=$state(false), warmed=$state(false), listDialog=$state(null), draft=$state(''), draftDesc=$state(''), formError=$state(''), viewer=$state(), previewError=$state(''), previewLoaded=$state(false), failure=$state(''), loading=$state(true), ready=$state(false);
  const available=$derived([{id:favorite,name:'Favorites',description:''},...lists]);
  const activeList=$derived(available.find(e=>e.id===active));
  const matches=(row,id)=>saved[id]?.includes(row.id) ?? false;
  const filtered=$derived.by(()=>{
    const tokens=q.toLowerCase().trim().split(/\s+/).filter(Boolean);
    return assets.filter(a=>(active==='all'||matches(a,active)) && tokens.every(t=>[a.name,a.slug,a.growthStage,a.season,a.shape].join(' ').toLowerCase().includes(t))).toSorted((a,b)=>{
      const delta=sort==='height'?(a.dimensions.height-b.dimensions.height):sort==='triangles'?((a.triangles||0)-(b.triangles||0)):a.name.localeCompare(b.name,undefined,{numeric:true});
      return order*(delta||a.name.localeCompare(b.name,undefined,{numeric:true}));
    });
  });
  const visible=$derived(filtered.slice((page-1)*perPage,page*perPage));
  const totalPages=$derived(Math.max(1,Math.ceil(filtered.length/perPage)));
  const fmt=(x)=>sizes.format(x);
  const dim=(a)=>[a.dimensions.width,a.dimensions.height,a.dimensions.depth].map(fmt).join(' × ')+' m';
  const get=(e)=>e.detail?.value ?? e.currentTarget?.value ?? '';
  $effect(()=>{
    if(ready){try{localStorage.setItem(STORE,JSON.stringify({lists,saved}));}catch{}}
  });
  onMount(()=>{
    try{ const s=JSON.parse(localStorage.getItem(STORE)||'{}');lists=Array.isArray(s.lists)?s.lists:[];saved=s.saved&&typeof s.saved==='object'?s.saved:{}; }catch{}
    ready=true;void load();
  });
  async function load(){
    loading=true; failure='';
    try{
      const res=await fetch(endpoint);
      if(!res.ok)throw Error('Catalog returned '+res.status);
      const doc=await res.json(), base=res.url || new URL(endpoint,location.href).href;
      if(!Array.isArray(doc.assets)) throw Error('Catalog format is invalid');
      const url=(p)=>new URL(p,base).href;
      assets=doc.assets.map(a=>({...a,model:url(a.model),thumbnail:url(a.thumbnail)}));
    }catch(err){ failure=err instanceof Error?err.message:'Catalog unavailable'; }
    finally{loading=false;}
  }
  function choose(id){active=id;page=1;}
  function toggle(asset,id){
    const set=new Set(saved[id]||[]);
    if(set.has(asset.id))set.delete(asset.id);else set.add(asset.id);
    saved={...saved,[id]:[...set]};
  }
  function showList(mode,asset=null){
    editing=false;listDialog={mode,asset,id:mode==='edit'?active:null};
    draft=mode==='edit'?activeList?.name||'':'';draftDesc=mode==='edit'?activeList?.description||'':'';formError='';
  }
  function saveList(){
    const name=draft.trim();if(!name)return;
    const id=listDialog.id||globalThis.crypto?.randomUUID?.()||('list-'+Date.now().toString(36)+Math.random().toString(36).slice(2,7));
    if(name.toLowerCase()==='all models'||available.some(l=>l.id!==id&&l.name.toLowerCase()===name.toLowerCase())){formError='That list name is already in use.';return;}
    if(listDialog.mode==='edit')lists=lists.map(l=>l.id===id?{...l,name,description:draftDesc.trim()}:l);
    else {lists=[...lists,{id,name,description:draftDesc.trim()}];if(listDialog.asset)toggle(listDialog.asset,id);else choose(id);}
    listDialog=null;
  }
  function deleteList(){
    const id=listDialog.id;lists=lists.filter(l=>l.id!==id);const next={...saved};delete next[id];saved=next;choose('all');listDialog=null;
  }
  async function preview(asset){
    selected=asset;previewLoaded=false;previewError='';
    try{ if(!warmed){await import('@google/model-viewer');warmed=true;} }
    catch{ if(selected?.id===asset.id)previewError='The 3D viewer could not load.'; }
  }
  async function focusSearch(e){
    if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k' || e.key==='/'&&!selected&&!listDialog&&!e.composedPath().some(t=>t instanceof HTMLElement&&/^(INPUT|TEXTAREA|Z-INPUT)$/.test(t.tagName))){
      e.preventDefault();choose('all');await tick();search?.shadowRoot?.querySelector('input')?.focus();
    }
  }
</script>
<svelte:window onkeydown={focusSearch}/>
<header class="top"><div class="shell masthead"><a class="mark" href="./" aria-label="Models home"><span aria-hidden="true">◇</span> Models</a><a href="https://github.com/tasteee/models" class="repo">GitHub ↗</a></div></header>
<main class="shell">
  <section class="hero" aria-labelledby="hero-title">
    <div class="hero-mark" aria-hidden="true">◇</div>
    <h1 id="hero-title">Your model library</h1>
    <p>Search, organize into lists, and inspect your models in 3D.</p>
    <search class="search">
      <z-input bind:this={search} label="Search all models" type="search" placeholder="Search all models…" value={q} oninput={(e)=>{q=get(e);if(q)active='all';page=1;}}>
        <span slot="prefix" aria-hidden="true">⌕</span>
        {#if q}<z-button slot="suffix" kind="plain" size="xs" aria-label="Clear search" onclick={()=>{q='';page=1;}}>×</z-button>{:else}<z-kbd slot="suffix" size="xs">/</z-kbd>{/if}
      </z-input>
    </search>
  </section>
  <section aria-label="Model library">
    <div class="listbar">
      <div role="group" aria-label="Filter by list" class="chips">
        <z-button kind={active==='all'?'soft':'outline'} tone={active==='all'?'primary':'neutral'} size="sm" aria-pressed={active==='all'} onclick={()=>choose('all')}>All models <span class="count">{assets.length}</span></z-button>
        {#each available as list (list.id)}
          <z-button kind={active===list.id?'soft':'outline'} tone={active===list.id?'primary':'neutral'} size="sm" aria-pressed={active===list.id} onclick={()=>choose(list.id)}>{list.id===favorite?'♡ ':''}{list.name} <span class="count">{assets.filter(a=>matches(a,list.id)).length}</span></z-button>
        {/each}
      </div>
      <z-button kind="solid" tone="primary" size="sm" onclick={()=>showList('new')}>＋ New list</z-button>
    </div>
    {#if activeList && activeList.id!==favorite}
      <div class="listdesc"><span>{activeList.description || 'No list description'}</span><z-button size="sm" kind="outline" onclick={()=>showList('edit')}>Edit list</z-button></div>
    {/if}
    <div class="subbar">
      <p role="status">{loading?'Loading models…':filtered.length===assets.length?assets.length+' models':filtered.length+' of '+assets.length+' models'}</p>
      <div class="sort"><z-select label="Sort models" size="sm" kind="outline" options={formats} value={sort} onchange={(e)=>{sort=get(e)||'name';page=1;}}></z-select>
        <z-button kind="outline" size="sm" aria-label={order===1?'Sort descending':'Sort ascending'} onclick={()=>{order=-order;page=1;}}>{order===1?'↑':'↓'}</z-button>
      </div>
    </div>
    {#if loading}<div class="empty"><z-spinner></z-spinner></div>
    {:else if failure}<div class="empty"><z-empty-state heading="Couldn’t open the model catalog" description={failure}><z-button onclick={load}>Try again</z-button></z-empty-state></div>
    {:else if !visible.length}<div class="empty"><z-empty-state heading={q?'No models match your search':active==='all'?'No models yet':'This list is empty'} description={q?'Try a different term or switch lists.':'Open a model to add it to a list.'}></z-empty-state></div>
    {:else}
      <div class="grid" aria-label="Models">
        {#each visible as model (model.id)}
          <z-card kind="filled" class="card">
            <div class="thumbwrap">
              <button class="thumb" aria-label={'Open 3D preview for '+model.name} onclick={()=>preview(model)}><img src={model.thumbnail} alt="" loading="lazy" decoding="async" width="512" height="512"/></button>
              <z-button class="favorite" size="sm" kind="solid" tone={matches(model,favorite)?'danger':'neutral'} is-icon aria-pressed={matches(model,favorite)} aria-label={(matches(model,favorite)?'Remove ':'Favorite ')+model.name} onclick={()=>toggle(model,favorite)}>{matches(model,favorite)?'♥':'♡'}</z-button>
              <z-badge class="measures" size="sm" kind="soft">{dim(model)}</z-badge>
            </div>
            <div class="cardbody">
              <h2><button class="title" onclick={()=>preview(model)}>{model.name}</button></h2>
              <z-button size="sm" kind="plain" is-icon aria-label={'Add '+model.name+' to a list'} onclick={()=>showList('assign',model)}>⋯</z-button>
              <div class="tags">{#each lists.filter(l=>matches(model,l.id)) as list (list.id)}<z-badge size="xs" kind="soft">{list.name}</z-badge>{/each}</div>
            </div>
          </z-card>
        {/each}
      </div>
      {#if totalPages>1}<nav class="pagination" aria-label="Model pages"><z-button kind="outline" is-disabled={page===1} onclick={()=>page--}>Previous</z-button><span>{page} / {totalPages}</span><z-button kind="outline" is-disabled={page===totalPages} onclick={()=>page++}>Next</z-button></nav>{/if}
    {/if}
  </section>
</main>
{#if selected}
  <z-dialog is-open size="xl" heading={selected.name} class="preview" onclose={()=>selected=null}>
    <div class="previewbody">
      <div class="viewstage">
        {#if warmed && !previewError}
          <model-viewer bind:this={viewer} src={selected.model} poster={selected.thumbnail} alt={selected.name+' interactive 3D model'} camera-controls touch-action="pan-y" exposure="1.1" shadow-intensity="0.5" camera-orbit="35deg 73deg auto" onload={()=>previewLoaded=true} onerror={()=>previewError='The GLB could not be displayed.'}></model-viewer>
          {#if !previewLoaded}<div class="viewstatus"><z-spinner></z-spinner><span>Loading 3D model…</span></div>{/if}
        {:else}
          <img src={selected.thumbnail} alt={selected.name}/>
          <div class="viewstatus">{#if !previewError}<z-spinner></z-spinner>{/if}<span>{previewError||'Loading 3D viewer…'}</span></div>
        {/if}
      </div>
      <aside aria-label="Model details" class="details">
        <h3>Model details</h3>
        <dl><div><dt>Dimensions</dt><dd>{dim(selected)}</dd></div><div><dt>Triangles</dt><dd>{ints.format(selected.triangles||0)}</dd></div><div><dt>Season</dt><dd>{selected.season}</dd></div><div><dt>Growth stage</dt><dd>{selected.growthStage}</dd></div></dl>
        <a class="plainlink" href={selected.model} target="_blank" rel="noreferrer">Open GLB ↗</a>
        <h3>Lists</h3>
        {#each available as list (list.id)}
          <z-button size="sm" kind={matches(selected,list.id)?'soft':'outline'} aria-pressed={matches(selected,list.id)} onclick={()=>toggle(selected,list.id)}>{matches(selected,list.id)?'✓ ':''}{list.name}</z-button>
        {/each}
        <z-button size="sm" kind="plain" onclick={()=>showList('new',selected)}>＋ New list</z-button>
      </aside>
    </div>
    <z-button slot="footer" kind="outline" onclick={()=>{if(viewer){viewer.cameraOrbit='35deg 73deg auto';viewer.cameraTarget='auto auto auto';viewer.jumpCameraToGoal?.();}}}>Reset view</z-button>
    <z-button slot="footer" kind="solid" onclick={()=>selected=null}>Close</z-button>
  </z-dialog>
{/if}
{#if listDialog}
  <z-dialog is-open heading={listDialog.mode==='edit'?'Edit list':listDialog.mode==='assign'?'Add to lists':'New list'} onclose={()=>listDialog=null}>
    <div class="listedit">
      {#if listDialog.mode==='assign'}
        <p>{listDialog.asset.name}</p>
        {#each available as list (list.id)}<z-button size="sm" kind={matches(listDialog.asset,list.id)?'soft':'outline'} aria-pressed={matches(listDialog.asset,list.id)} onclick={()=>toggle(listDialog.asset,list.id)}>{matches(listDialog.asset,list.id)?'✓ ':''}{list.name}</z-button>{/each}
        <z-button size="sm" kind="plain" onclick={()=>showList('new',listDialog.asset)}>＋ New list</z-button>
      {:else}
        <z-input label="List name" placeholder="List name" value={draft} oninput={(e)=>{draft=get(e);formError='';}} onkeydown={(e)=>{if(e.key==='Enter')saveList();}}></z-input>
        <z-input label="Description (optional)" placeholder="Description (optional)" value={draftDesc} oninput={(e)=>draftDesc=get(e)}></z-input>
        {#if formError}<p role="alert">{formError}</p>{/if}
        {#if listDialog.mode==='edit'}
          {#if editing}<p>This removes the list, not its models.</p><z-button size="sm" tone="danger" kind="outline" onclick={()=>{deleteList();editing=false;}}>Confirm delete list</z-button>
          {:else}<z-button size="sm" tone="danger" kind="plain" onclick={()=>editing=true}>Delete list</z-button>{/if}
        {/if}
      {/if}
    </div>
    <z-button slot="footer" kind="outline" onclick={()=>{listDialog=null;editing=false;}}>{listDialog.mode==='assign'?'Done':'Cancel'}</z-button>
    {#if listDialog.mode!=='assign'}<z-button slot="footer" kind="solid" tone="primary" is-disabled={!draft.trim()} onclick={saveList}>{listDialog.mode==='edit'?'Save':'Create list'}</z-button>{/if}
  </z-dialog>
{/if}
