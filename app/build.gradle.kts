import java.util.Properties

plugins { id("com.android.application") }

// Assinatura: ~/watchface-signing/signing.properties (fora do git)
val signProps = Properties().apply {
    val f = file(System.getProperty("user.home") + "/watchface-signing/signing.properties")
    if (f.exists()) f.inputStream().use { load(it) }
}

android {
    namespace = "com.igorbarros.modularglass"
    compileSdk = 36

    defaultConfig {
        applicationId = "com.igorbarros.modularglass.watchface"
        minSdk = 34
        targetSdk = 34
        versionCode = 1
        versionName = "1.0.0"
    }
    signingConfigs {
        create("release") {
            if (signProps.isNotEmpty()) {
                storeFile = file(signProps.getProperty("storeFile"))
                storePassword = signProps.getProperty("storePassword")
                keyAlias = signProps.getProperty("keyAlias")
                keyPassword = signProps.getProperty("keyPassword")
            }
        }
    }
    buildTypes {
        release {
            isMinifyEnabled = false
            isShrinkResources = false
            signingConfig = signingConfigs.getByName("release")
        }
        debug { signingConfig = signingConfigs.getByName("release") }
    }
    androidResources { noCompress += listOf("ttf") }
}
