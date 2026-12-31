// Eigene Webseite ohne claude.ai: direkte Verbindung der Handys (WebRTC). Gleiche Form wie der Live-Raum.
// Stern: Gäste senden an den Gastgeber, der verteilt den Stand aller.
import {Peer} from 'peerjs';
export const p2p = {join(name, host) {
  return new Promise((ok, fail) => {
    const peer = host ? new Peer(name, window.PEER_OPTS) : new Peer(window.PEER_OPTS), mine = {}, others = new Map(), conns = new Set();
    let link = null, left = false, at = Date.now();
    const put = (id, p) => { if (!p || typeof p !== 'object' || JSON.stringify(p).length > 6000) return; const j = JSON.stringify(p), o = others.get(id); if (o?.j !== j) others.set(id, {j, presence: p, updatedAt: Date.now()}) };
    const out = (c, d) => { if (c?.open) try { c.send(d) } catch {} };
    const room = {
      presence(patch) { for (const [k, v] of Object.entries(patch)) v === null ? delete mine[k] : mine[k] = v; at = Date.now();
        if (!host) return out(link, mine); const all = [[peer.id, mine], ...[...others].map(([id, o]) => [id, o.presence])]; conns.forEach(c => out(c, all)) },
      peers: () => [{peer: peer.id, sameTab: true, presence: mine, updatedAt: at}, ...[...others].map(([id, o]) => ({peer: id, presence: o.presence, updatedAt: o.updatedAt}))],
      leave() { left = true; peer.destroy() },
    };
    const dial = () => { if (left) return; link = peer.connect(name, {reliable: true, serialization: 'json'});
      link.on('data', l => { if (!Array.isArray(l)) return; const ids = new Set(); for (const e of l.slice(0, 8)) if (Array.isArray(e) && typeof e[0] === 'string' && e[0] !== peer.id) { ids.add(e[0]); put(e[0], e[1]) } for (const id of others.keys()) if (!ids.has(id)) others.delete(id) });
      link.on('open', () => out(link, mine)); link.on('close', () => { others.clear(); setTimeout(dial, 1500) }) };
    peer.on('open', () => { if (!host) dial(); ok(room) });
    if (host) peer.on('connection', c => { if (conns.size >= 6) return c.close(); conns.add(c); c.on('data', p => put(c.peer, p)); c.on('close', () => { conns.delete(c); others.delete(c.peer) }) });
    peer.on('error', e => { if (e.type === 'peer-unavailable') return void setTimeout(dial, 2000); fail(e) });
    peer.on('disconnected', () => { if (!left && !peer.destroyed) setTimeout(() => { try { peer.reconnect() } catch {} }, 2000) });
  });
}};
