CREATE OR REPLACE PROCEDURE transfer_funds(
    p_sender_id INT,
    p_receiver_id INT,
    p_amount DECIMAL
)
LANGUAGE plpgsql
AS $$
BEGIN
    -- STEP 1: Deduct from Sender
    UPDATE account 
	SET balance = balance - p_amount
    WHERE account_id = p_sender_id;
	
    -- STEP 2: Add to Receiver
    UPDATE account
    SET balance = balance + p_amount
    WHERE account_id = p_receiver_id;
    
    -- STEP 3: Record the Transaction
    INSERT INTO transactions 
	(account_id, transaction_type, amount, transaction_date)
	VALUES(p_sender_id, 'Transfer', p_amount, NOW());
    
    -- STEP 4: Save
    COMMIT;
END;
$$;
	