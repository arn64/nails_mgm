# Salón de Belleza (Odoo 19)

El módulo gestiona servicios de uñas y cejas, clientas, técnicas y citas desde el menú **Salón de Belleza**.

## Flujo de trabajo

1. Revise precios y duraciones en **Servicios** y registre las técnicas y su porcentaje de comisión.
2. Cree una cita con clienta, técnica, fecha y uno o más servicios. La duración se propone desde el catálogo y se puede ajustar.
3. Confirme la cita. Odoo rechaza otra cita confirmada o realizada de la misma técnica que se solape en horario. Las citas consecutivas son válidas.
4. Marque la cita como realizada o cancélela. El historial de la clienta y las estadísticas de la técnica se actualizan.
5. Si necesita crear un pedido mediante Ventas, pulse **Crear pedido** en una cita confirmada o realizada. Cada servicio genera una línea con su precio acordado. Un servicio sin producto vinculado crea automáticamente un producto de tipo servicio; el pedido queda enlazado a la cita. La creación del pedido requiere permisos de Ventas.

Mientras una cita sigue en borrador, su subtotal usa los precios actuales del catálogo. Al solicitar la confirmación o confirmar directamente, se guardan el nombre y el precio acordado de cada servicio; los cambios posteriores en el catálogo no alteran esa cita. Los servicios de una cita con precio fijado no se editan; para pactar otros servicios, cree otra cita. El pedido de venta creado desde la cita usa los precios acordados. Los impuestos y descuentos se gestionan en el pedido de venta.

En una actualización, las citas que ya estaban por confirmar, confirmadas, realizadas o canceladas reciben como referencia los precios disponibles en ese momento. Si el catálogo cambió desde la reserva original, el módulo no puede reconstruir automáticamente el precio histórico.

## Informes de citas

En **Salón de Belleza > Informes > Totales de citas** se muestran la cantidad de citas y la suma de sus importes, agrupadas por estado. Puede cambiar a gráfico, filtrar por fecha o estado y agrupar por técnica, día o mes. La lista de **Citas** también muestra al pie de la columna la suma de las citas visibles en la página; para el total de todas las citas filtradas, use el informe.

El importe de las citas **realizadas** representa el subtotal de los servicios acordados al confirmar. La tabla dinámica también permite compararlo con el **cobrado neto** por estado; si se cobran servicios adicionales durante el arreglo, el cobrado neto puede ser mayor.

## Cobros y devoluciones

En una cita confirmada o realizada, pulse **Registrar cobro** e indique importe, fecha, método y referencia opcional. Puede registrar pagos parciales o cobros adicionales cuando el precio final supere el subtotal de servicios acordado. El cobrado neto puede superar ese subtotal y el pendiente de cobro permanece en cero. **Registrar devolución** anota un reembolso real y reduce el cobrado neto; no permite devolver más de lo recibido. Si un movimiento se registró por error, ábralo y pulse **Anular registro**: queda visible en la cita, deja de contar en los informes y conserva quién lo anuló y cuándo. Una cita cancelada muestra el saldo cobrado que no se ha devuelto, sin imponer una política de reembolso.

**Salón de Belleza > Informes > Cobros de citas** muestra el cobrado neto por fecha de pago y estado actual de la cita. Las devoluciones se restan. Estos registros son un control operativo del salón: no crean asientos contables ni concilian facturas de Odoo.

La reserva web está disponible de 8:30 a 11:30 am y de 1:30 a 4:30 pm, solo en los días de trabajo configurados. Por defecto son de lunes a viernes.

Para cambiarlos, entre en **Salón de Belleza > Configuración > Días de trabajo** (requiere el rol **Configuración del salón**), marque los días que el salón abre y pulse **Guardar**. Debe quedar al menos un día marcado. La web no ofrece huecos en los días desactivados y rechaza una reserva enviada para esos días. Las citas creadas desde el backend no se limitan por día, para que el personal pueda hacer excepciones.

El rol **Configuración del salón** da acceso al menú **Configuración**. Para asignarlo, un administrador abre **Ajustes > Usuarios y compañías > Usuarios**, elige el usuario y, en la sección **Salón de Belleza**, selecciona **Configuración del salón**. Los administradores de Odoo ya lo tienen.

Si se activan el sábado o el domingo, esos días aparecen en amarillo en la web y las solicitudes quedan pendientes de confirmación de la técnica.

## Zona horaria de Cuba

La conversión usa `America/Havana` mediante `pytz`. La excepción horaria cubana de 2026–2027 requiere `pytz` 2026.6 o posterior (base IANA 2026f). Después de actualizar `pytz` en el entorno Python de Odoo, reinicie el servidor; al desplegar, actualice también la dependencia en el entorno del servidor.

## Verificación

Con PostgreSQL disponible, desde la carpeta raíz del proyecto:

```bash
/Volumes/ExtWorkPro/Work/odoo/odoo_19/odoo/venv_19/bin/python \
  /Volumes/ExtWorkPro/Work/odoo/odoo_19/odoo/odoo-bin \
  -c odoo.conf -d nails_mgm_19 -i beauty_salon \
  --test-enable --test-tags /beauty_salon --stop-after-init --no-http
```

Para una base que ya tenga el módulo instalado, sustituya `-i` por `-u`.
