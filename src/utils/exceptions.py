class PokeApiError(Exception):
    """Error base para problemas relacionados con PokeAPI."""


class PokeApiTimeoutError(PokeApiError):
    """La peticion a PokeAPI excedio el tiempo de espera."""


class PokeApiClientError(PokeApiError):
    """Fallo general al intentar comunicarse con PokeAPI."""


class ApiInspectionError(Exception):
    """Error base para inspeccionar recursos genericos de PokeAPI."""


class ApiInspectionValidationError(ApiInspectionError):
    """La entrada para inspeccionar un endpoint no es valida."""


class ApiInspectionNotFoundError(ApiInspectionError):
    """No se encontro el endpoint o recurso solicitado."""


class ApiInspectionServiceError(ApiInspectionError):
    """Ocurrio un problema al analizar la respuesta del endpoint."""


class PokemonServiceError(Exception):
    """Error base para la capa de servicios de Pokemon."""


class PokemonValidationError(PokemonServiceError):
    """La entrada recibida para buscar el Pokemon no es valida."""


class PokemonNotFoundError(PokemonServiceError):
    """No se encontro el Pokemon solicitado."""
