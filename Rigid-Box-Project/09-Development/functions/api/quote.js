/**
 * Cloudflare Pages Function: receive RFQ form data and forward to Brevo inbox.
 * Set BREVO_API_KEY and BREVO_SENDER_EMAIL in Cloudflare Pages > Settings > Environment variables.
 */
export async function onRequestPost(context) {
  const { request, env } = context;
  const ALLOW_ORIGIN = env.ALLOW_ORIGIN || '*';

  if (request.method !== 'POST') {
    return new Response(JSON.stringify({ ok: false, error: 'Method not allowed' }), {
      status: 405,
      headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': ALLOW_ORIGIN }
    });
  }

  try {
    const form = await request.formData();
    const name = (form.get('name') || '').toString().trim();
    const email = (form.get('email') || '').toString().trim();
    const whatsapp = (form.get('whatsapp') || '').toString().trim();
    const company = (form.get('company') || '').toString().trim();
    const country = (form.get('country') || '').toString().trim();
    const boxStyle = (form.get('box_style') || '').toString().trim();
    const boxSize = (form.get('box_size') || '').toString().trim();
    const quantity = (form.get('quantity') || '').toString().trim();
    const requirements = (form.get('requirements') || '').toString().trim();
    const destination = (form.get('destination') || '').toString().trim();
    const material = (form.get('material') || '').toString().trim();
    const swatch = (form.get('swatch') || '').toString().trim();
    const attr = {};
    for (const [k, v] of form.entries()) {
      if (k.startsWith('attr_') || k === 'landing_page' || k === 'page_url') attr[k] = String(v).slice(0, 300);
    }
    const file = form.get('file');

    const honeypot = (form.get('website') || '').toString().trim();
    if (honeypot) {
      return new Response(JSON.stringify({ ok: true, message: 'Inquiry received.' }), {
        status: 200,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': ALLOW_ORIGIN }
      });
    }

    if (!name || !email || !whatsapp || !country || !quantity) {
      return new Response(JSON.stringify({ ok: false, error: 'Missing required fields' }), {
        status: 400,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': ALLOW_ORIGIN }
      });
    }

    const brevoKey = env.BREVO_API_KEY;
    const senderEmail = env.BREVO_SENDER_EMAIL || 'noreply@example.com';
    if (!brevoKey) {
      return new Response(JSON.stringify({ ok: false, error: 'Brevo API key not configured' }), {
        status: 500,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': ALLOW_ORIGIN }
      });
    }

    const htmlContent = `
      <h2>New rigid box inquiry</h2>
      <table border="0" cellpadding="6" style="font-family:sans-serif">
        <tr><td><b>Name</b></td><td>${escapeHtml(name)}</td></tr>
        <tr><td><b>Email</b></td><td>${escapeHtml(email)}</td></tr>
        <tr><td><b>WhatsApp / Phone</b></td><td>${escapeHtml(whatsapp)}</td></tr>
        <tr><td><b>Company</b></td><td>${escapeHtml(company)}</td></tr>
        <tr><td><b>Country</b></td><td>${escapeHtml(country)}</td></tr>
        <tr><td><b>Box style</b></td><td>${escapeHtml(boxStyle)}</td></tr>
        <tr><td><b>Box size</b></td><td>${escapeHtml(boxSize)}</td></tr>
        <tr><td><b>Quantity</b></td><td>${escapeHtml(quantity)}</td></tr>
        <tr><td><b>Delivery postcode / port</b></td><td>${escapeHtml(destination)}</td></tr>
        <tr><td><b>Material / swatch code</b></td><td>${escapeHtml(material)} ${escapeHtml(swatch)}</td></tr>
        <tr><td><b>Requirements</b></td><td>${escapeHtml(requirements).replace(/\n/g, '<br>')}</td></tr>
        <tr><td><b>Source / campaign</b></td><td>${escapeHtml(JSON.stringify(attr))}</td></tr>
      </table>
      <p>Reply directly to this email to respond to the customer.</p>
    `;

    const payload = {
      sender: { email: senderEmail, name: 'RigidLuxe RFQ' },
      to: [{ email: env.QUOTE_TO_EMAIL || 'bpf2000@foxmail.com', name: 'RigidLuxe Sales' }],
      replyTo: { email, name },
      subject: `RFQ from ${name} — ${quantity} ${boxStyle || 'rigid boxes'}`,
      htmlContent
    };

    if (file && file.size > 15 * 1024 * 1024) {
      return new Response(JSON.stringify({ ok: false, error: 'Attachment is larger than 15 MB. Please email it or share a link.' }), {
        status: 413,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': ALLOW_ORIGIN }
      });
    }

    if (file && file.size > 0) {
      const arrayBuffer = await file.arrayBuffer();
      const base64 = arrayBufferToBase64(arrayBuffer);
      payload.attachment = [{ name: file.name, content: base64 }];
    }

    const brevoRes = await fetch('https://api.brevo.com/v3/smtp/email', {
      method: 'POST',
      headers: {
        'Accept': 'application/json',
        'Content-Type': 'application/json',
        'api-key': brevoKey
      },
      body: JSON.stringify(payload)
    });

    if (!brevoRes.ok) {
      const errText = await brevoRes.text();
      return new Response(JSON.stringify({ ok: false, error: 'Brevo send failed', details: errText }), {
        status: 502,
        headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': ALLOW_ORIGIN }
      });
    }

    return new Response(JSON.stringify({ ok: true, message: 'Inquiry sent. We will reply within 1 business day.' }), {
      status: 200,
      headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': ALLOW_ORIGIN }
    });
  } catch (err) {
    return new Response(JSON.stringify({ ok: false, error: err.message }), {
      status: 500,
      headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': ALLOW_ORIGIN }
    });
  }
}

function escapeHtml(text) {
  return String(text).replace(/[&<>"']/g, (m) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m]));
}

function arrayBufferToBase64(buffer) {
  const bytes = new Uint8Array(buffer);
  let binary = '';
  for (let i = 0; i < bytes.byteLength; i++) {
    binary += String.fromCharCode(bytes[i]);
  }
  return btoa(binary);
}
