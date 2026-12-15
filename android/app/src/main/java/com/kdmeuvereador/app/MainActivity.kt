package com.kdmeuvereador.app

import android.annotation.SuppressLint
import android.content.Intent
import android.graphics.Color
import android.net.Uri
import android.os.Bundle
import android.view.Gravity
import android.view.View
import android.webkit.WebResourceError
import android.webkit.WebResourceRequest
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.Button
import android.widget.FrameLayout
import android.widget.LinearLayout
import android.widget.ProgressBar
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity

/**
 * KD MEU VEREADOR — app Android.
 *
 * Abre direto na tela inicial/menu principal do site ao vivo, com o menu
 * principal sempre fixo no topo da página. Carregar o site (e não uma
 * cópia embutida) faz o APK mostrar sempre a versão atualizada publicada.
 * Só permissão de internet; sem rastreamento.
 */
class MainActivity : AppCompatActivity() {

    private lateinit var webView: WebView
    private lateinit var telaErro: LinearLayout
    private lateinit var progresso: ProgressBar

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        val raiz = FrameLayout(this)
        raiz.setBackgroundColor(Color.parseColor("#F2F5F8"))

        webView = WebView(this)
        webView.layoutParams = FrameLayout.LayoutParams(
            FrameLayout.LayoutParams.MATCH_PARENT,
            FrameLayout.LayoutParams.MATCH_PARENT
        )
        with(webView.settings) {
            javaScriptEnabled = true
            domStorageEnabled = true
            loadWithOverviewMode = true
            useWideViewPort = true
            builtInZoomControls = true
            displayZoomControls = false
        }
        webView.webViewClient = object : WebViewClient() {
            override fun shouldOverrideUrlLoading(
                view: WebView,
                request: WebResourceRequest
            ): Boolean {
                val url = request.url
                val esquema = url.scheme ?: ""
                if (esquema == "http" || esquema == "https") {
                    val doSite = url.host == HOST_SITE &&
                        (url.path ?: "").startsWith(CAMINHO_SITE)
                    if (doSite) return false
                }
                // Link oficial externo (Câmara, Prefeitura, e-mail etc.):
                // abre no navegador/app do celular, fora do WebView.
                return try {
                    startActivity(Intent(Intent.ACTION_VIEW, url))
                    true
                } catch (e: Exception) {
                    true
                }
            }

            override fun onPageStarted(view: WebView, url: String, favicon: android.graphics.Bitmap?) {
                progresso.visibility = View.VISIBLE
            }

            override fun onPageFinished(view: WebView, url: String) {
                progresso.visibility = View.GONE
            }

            override fun onReceivedError(
                view: WebView,
                request: WebResourceRequest,
                error: WebResourceError
            ) {
                if (request.isForMainFrame) {
                    progresso.visibility = View.GONE
                    webView.visibility = View.GONE
                    telaErro.visibility = View.VISIBLE
                }
            }
        }
        raiz.addView(webView)

        progresso = ProgressBar(this)
        val lpProgresso = FrameLayout.LayoutParams(
            FrameLayout.LayoutParams.WRAP_CONTENT,
            FrameLayout.LayoutParams.WRAP_CONTENT
        )
        lpProgresso.gravity = Gravity.CENTER
        progresso.layoutParams = lpProgresso
        raiz.addView(progresso)

        telaErro = montarTelaErro()
        telaErro.visibility = View.GONE
        raiz.addView(telaErro)

        setContentView(raiz)

        if (savedInstanceState == null) {
            webView.loadUrl(URL_INICIAL)
        } else {
            webView.restoreState(savedInstanceState)
        }
    }

    private fun montarTelaErro(): LinearLayout {
        val coluna = LinearLayout(this)
        coluna.orientation = LinearLayout.VERTICAL
        coluna.gravity = Gravity.CENTER
        coluna.setPadding(64, 64, 64, 64)
        coluna.layoutParams = FrameLayout.LayoutParams(
            FrameLayout.LayoutParams.MATCH_PARENT,
            FrameLayout.LayoutParams.MATCH_PARENT
        )

        val titulo = TextView(this)
        titulo.text = "KD MEU VEREADOR"
        titulo.textSize = 24f
        titulo.setTextColor(Color.parseColor("#123F68"))
        titulo.gravity = Gravity.CENTER
        coluna.addView(titulo)

        val mensagem = TextView(this)
        mensagem.text = "Não consegui carregar o app. Confira a internet do celular e tente de novo."
        mensagem.textSize = 17f
        mensagem.gravity = Gravity.CENTER
        mensagem.setPadding(0, 32, 0, 32)
        coluna.addView(mensagem)

        val botao = Button(this)
        botao.text = "Tentar de novo"
        botao.setOnClickListener {
            telaErro.visibility = View.GONE
            webView.visibility = View.VISIBLE
            webView.loadUrl(URL_INICIAL)
        }
        coluna.addView(botao)
        return coluna
    }

    override fun onSaveInstanceState(outState: Bundle) {
        super.onSaveInstanceState(outState)
        webView.saveState(outState)
    }

    @Deprecated("Deprecated in Java")
    override fun onBackPressed() {
        when {
            telaErro.visibility == View.VISIBLE -> finish()
            webView.canGoBack() -> webView.goBack()
            else -> {
                // Página de tela única: se não está na tela inicial,
                // o voltar retorna ao menu principal; na tela inicial, sai.
                webView.evaluateJavascript(
                    "(function(){var d=document.getElementById('dashboard');" +
                        "if(d && d.hidden){voltarDashboard();return 'voltou';}" +
                        "return 'inicio';})()"
                ) { resultado ->
                    if (resultado == null || resultado.contains("inicio")) {
                        finish()
                    }
                }
            }
        }
    }

    companion object {
        private const val HOST_SITE = "franklimcarvalho.github.io"
        private const val CAMINHO_SITE = "/kd-meu-vereador"
        private const val URL_INICIAL =
            "https://franklimcarvalho.github.io/kd-meu-vereador/"
    }
}
