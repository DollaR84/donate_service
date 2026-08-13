from dishka import Provider, Scope, provide

from application import interactors


class AppProvider(Provider):

    create_donation_interactor = provide(interactors.CreateDonation, scope=Scope.REQUEST)
    delete_donation_by_order_id_interactor = provide(interactors.DeleteDonationByOrderId, scope=Scope.REQUEST)
    get_donation_by_id_interactor = provide(interactors.GetDonationById, scope=Scope.REQUEST)
    get_donation_by_order_id_interactor = provide(interactors.GetDonationByOrderId, scope=Scope.REQUEST)
    get_donations_interactor = provide(interactors.GetDonations, scope=Scope.REQUEST)
    get_donations_by_status_interactor = provide(interactors.GetDonationsByStatus, scope=Scope.REQUEST)
    get_donation_exists_by_order_id_interactor = provide(interactors.GetDonationExistsByOrderId, scope=Scope.REQUEST)
    update_donation_status_interactor = provide(interactors.UpdateDonationStatus, scope=Scope.REQUEST)

    create_payment_event_interactor = provide(interactors.CreatePaymentEvent, scope=Scope.REQUEST)
    delete_payment_event_by_id_interactor = provide(interactors.DeletePaymentEventById, scope=Scope.REQUEST)
    delete_payment_event_by_order_id_interactor = provide(interactors.DeletePaymentEventByOrderId, scope=Scope.REQUEST)
    get_payment_event_by_id_interactor = provide(interactors.GetPaymentEventById, scope=Scope.REQUEST)
    get_payment_events_by_order_id_interactor = provide(interactors.GetPaymentEventsByOrderId, scope=Scope.REQUEST)
    get_unlink_payment_events_interactor = provide(interactors.GetUnlinkPaymentEvents, scope=Scope.REQUEST)
    update_payment_event_processing_result_interactor = provide(
        interactors.UpdatePaymentEventProcessingResult,
        scope=Scope.REQUEST
    )
